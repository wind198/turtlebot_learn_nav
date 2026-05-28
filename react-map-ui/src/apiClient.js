export function createApiClient(baseUrl) {
  async function request(path, options = {}) {
    const response = await fetch(`${baseUrl}${path}`, {
      headers: { "Content-Type": "application/json", ...(options.headers || {}) },
      ...options,
    });
    const body = await response.json().catch(() => ({}));
    if (!response.ok) {
      throw new Error(body.error || `request failed: ${response.status}`);
    }
    return body;
  }

  return {
    setMode(mode) {
      return request("/mode", {
        method: "POST",
        body: JSON.stringify({ mode }),
      });
    },
    createMission(goal) {
      return request("/missions", {
        method: "POST",
        body: JSON.stringify(goal),
      });
    },
    cancelMission() {
      return request("/missions/current", { method: "DELETE" });
    },
    streamUrl() {
      return baseUrl.replace("http", "ws") + "/stream";
    },
  };
}
