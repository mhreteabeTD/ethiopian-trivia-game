const WebApp = typeof window !== 'undefined' ? window.Telegram?.WebApp : null;

export function init() {
  if (!WebApp) return null;
  WebApp.ready();
  WebApp.expand();
  return WebApp;
}

export function getUser() {
  return WebApp?.initDataUnsafe?.user ?? null;
}

export function getInitData() {
  return WebApp?.initData ?? '';
}

export function getColorScheme() {
  return WebApp?.colorScheme ?? 'light';
}

export function close() {
  WebApp?.close();
}

export function hapticFeedback(type = 'impact', style = 'light') {
  if (type === 'notification') {
    WebApp?.HapticFeedback?.notificationOccurred(style);
  } else {
    WebApp?.HapticFeedback?.impactOccurred(style);
  }
}

export { WebApp };
