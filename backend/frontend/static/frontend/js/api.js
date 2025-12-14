async function apiGetLatest() {
  try {
    const res = await fetch("/api/measurements/latest/");
    if (!res.ok) return null;
    return await res.json();
  } catch (e) {
    console.error(e);
    return null;
  }
}
