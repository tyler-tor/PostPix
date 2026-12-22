import React, { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";

// Light / dark / system preference, chosen in the account menu (or on the login
// page). Stored in localStorage so it survives reloads. "system" follows the OS
// setting and updates live when it changes. The <html data-theme> attribute is
// what styles/tokens.css reads; index.html sets it once before the first paint,
// and this keeps it (and the browser's theme-color) up to date afterwards.
const STORAGE_KEY = "postpix.theme";
const CHOICES = ["system", "light", "dark"];
const BAR_COLOR = { light: "#F3F6F5", dark: "#0B1413" };

const readChoice = () => {
  try {
    const saved = window.localStorage.getItem(STORAGE_KEY);
    if (CHOICES.includes(saved)) return saved;
  } catch {
    // localStorage can be blocked; fall through
  }
  return "system";
};

const systemPrefersDark = () =>
  typeof window !== "undefined" && !!window.matchMedia &&
  window.matchMedia("(prefers-color-scheme: dark)").matches;

const ThemeContext = createContext({ theme: "system", resolved: "light", setTheme: () => {} });

export function ThemeProvider({ children }) {
  const [theme, setThemeState] = useState(readChoice);
  const [systemDark, setSystemDark] = useState(systemPrefersDark);

  // Follow OS changes (only matters while the choice is "system").
  useEffect(() => {
    if (!window.matchMedia) return undefined;
    const query = window.matchMedia("(prefers-color-scheme: dark)");
    const onChange = (e) => setSystemDark(e.matches);
    query.addEventListener("change", onChange);
    return () => query.removeEventListener("change", onChange);
  }, []);

  const resolved = theme === "system" ? (systemDark ? "dark" : "light") : theme;

  useEffect(() => {
    document.documentElement.dataset.theme = resolved;
    document.querySelector('meta[name="theme-color"]')?.setAttribute("content", BAR_COLOR[resolved]);
  }, [resolved]);

  const setTheme = useCallback((next) => {
    if (!CHOICES.includes(next)) return;
    setThemeState(next);
    try {
      window.localStorage.setItem(STORAGE_KEY, next);
    } catch {
      // ignore
    }
  }, []);

  const value = useMemo(() => ({ theme, resolved, setTheme }), [theme, resolved, setTheme]);
  return <ThemeContext.Provider value={value}>{children}</ThemeContext.Provider>;
}

// { theme: "system" | "light" | "dark", resolved: "light" | "dark", setTheme(choice) }
export function useTheme() {
  return useContext(ThemeContext);
}
