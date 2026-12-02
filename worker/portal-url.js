const PORTAL_HOSTS = new Map([
  ["production", "customer-portal.paddle.com"],
  ["sandbox", "sandbox-customer-portal.paddle.com"],
]);

export function publicPaddlePortalURL(value, environment) {
  if (typeof value !== "string") return null;

  let url;
  try {
    url = new URL(value.trim());
  } catch {
    return null;
  }
  if (
    url.protocol !== "https:" ||
    url.hostname !== PORTAL_HOSTS.get(environment) ||
    url.port ||
    url.username ||
    url.password ||
    !/^\/cpl_[a-z0-9]+\/?$/.test(url.pathname) ||
    url.href.includes("?") ||
    url.href.includes("#")
  ) return null;

  return url.href;
}
