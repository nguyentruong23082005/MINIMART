import * as Location from "expo-location";

const GOONG_API_KEY = process.env.EXPO_PUBLIC_GOONG_API_KEY?.trim() || "";
let hasWarnedMissingGoongKey = false;

const getGoongApiKey = (): string | null => {
  if (GOONG_API_KEY) {
    return GOONG_API_KEY;
  }

  if (!hasWarnedMissingGoongKey) {
    console.warn(
      "[LocationService] Missing EXPO_PUBLIC_GOONG_API_KEY. Goong geocoding is disabled.",
    );
    hasWarnedMissingGoongKey = true;
  }

  return null;
};

export interface Coordinates {
  latitude: number;
  longitude: number;
}

export const getCurrentCoordinates = async (): Promise<Coordinates | null> => {
  try {
    const { status } = await Location.requestForegroundPermissionsAsync();

    if (status !== "granted") {
      return null;
    }

    // Try to get last known position first (faster and doesn't hang)
    const lastLoc = await Location.getLastKnownPositionAsync();
    if (lastLoc) {
      return {
        latitude: lastLoc.coords.latitude,
        longitude: lastLoc.coords.longitude,
      };
    }

    // Wrap in Promise.race to prevent infinite hang on web/android
    const loc = await Promise.race([
      Location.getCurrentPositionAsync({
        accuracy: Location.Accuracy.Balanced,
      }),
      new Promise<never>((_, reject) =>
        setTimeout(() => reject(new Error("Timeout getting location")), 10000)
      )
    ]);

    return {
      latitude: loc.coords.latitude,
      longitude: loc.coords.longitude,
    };
  } catch (err) {
    console.warn("[LocationService] GPS error:", err);
    return null;
  }
};
// kiem tra xem co api key hay khong, neu khong co thi tra ve "Vi tri hien tai" de hien thi tren UI, neu co thi moi goi API de lay dia chi
export const reverseGeocodeToText = async (
  latitude: number,
  longitude: number,
): Promise<string> => {
  const apiKey = getGoongApiKey();

  if (!apiKey) {
    return "Vi tri hien tai";
  }

  try {
    const url = `https://rsapi.goong.io/Geocode?latlng=${latitude},${longitude}&api_key=${apiKey}`;
    const res = await fetch(url);

    if (!res.ok) {
      console.warn(
        `[LocationService] Goong reverse geocode HTTP ${res.status}`,
      );
      return "Vi tri hien tai";
    }

    const data = await res.json();

    if (data?.results?.length > 0) {
      const addr = data.results[0].formatted_address;

      if (addr) {
        return addr;
      }
    }
  } catch (err) {
    console.warn("[LocationService] Goong reverse geocode error:", err);
  }

  return "Vi tri hien tai";
};

export const reverseGeocodeToDetails = async (
  latitude: number,
  longitude: number,
): Promise<{ province: string; district: string; street: string } | null> => {
  const apiKey = getGoongApiKey();

  if (!apiKey) {
    return null;
  }

  try {
    const url = `https://rsapi.goong.io/Geocode?latlng=${latitude},${longitude}&api_key=${apiKey}`;
    const res = await fetch(url);

    if (!res.ok) {
      return null;
    }

    const data = await res.json();

    if (data?.results?.length > 0) {
      const result = data.results[0];
      const compound = result.compound;

      if (compound) {
        return {
          province: compound.province || "",
          district: compound.district || "",
          street:
            [compound.street, compound.commune].filter(Boolean).join(", ") ||
            result.formatted_address ||
            "",
        };
      }

      if (result.formatted_address) {
        const parts = result.formatted_address.split(", ");

        return {
          province: parts.length > 0 ? parts[parts.length - 1] : "",
          district: parts.length > 1 ? parts[parts.length - 2] : "",
          street:
            parts.length > 2
              ? parts.slice(0, -2).join(", ")
              : result.formatted_address,
        };
      }
    }
  } catch (err) {
    console.warn("[LocationService] Goong reverse details error:", err);
  }

  return null;
};

export const geocodeAddress = async (
  addressText: string,
): Promise<{ lat: number; lng: number } | null> => {
  const apiKey = getGoongApiKey();

  if (!apiKey) {
    return null;
  }

  try {
    const url = `https://rsapi.goong.io/geocode?address=${encodeURIComponent(addressText)}&api_key=${apiKey}`;
    const res = await fetch(url);

    if (!res.ok) {
      console.warn(`[LocationService] Goong geocode HTTP ${res.status}`);
      return null;
    }

    const data = await res.json();

    if (data?.results?.length > 0) {
      const { lat, lng } = data.results[0].geometry.location;
      return { lat, lng };
    }
  } catch (err) {
    console.warn("[LocationService] Goong geocode error:", err);
  }

  return null;
};
