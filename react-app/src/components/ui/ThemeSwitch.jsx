import React from "react";
import { FiMonitor, FiMoon, FiSun } from "react-icons/fi";
import { useTheme } from "../../context/Theme";

const OPTIONS = [
  { value: "system", label: "System", Icon: FiMonitor },
  { value: "light", label: "Light", Icon: FiSun },
  { value: "dark", label: "Dark", Icon: FiMoon },
];

// Three toggle buttons: follow the device, or always light / always dark.
const ThemeSwitch = ({ showLabel = true }) => {
  const { theme, setTheme } = useTheme();
  return (
    <div className="theme-switch">
      {showLabel && <span className="theme-switch-label" aria-hidden="true">Theme</span>}
      <div className="segmented" role="group" aria-label="Colour theme">
        {OPTIONS.map(({ value, label, Icon }) => (
          <button
            key={value}
            type="button"
            aria-pressed={theme === value}
            onClick={() => setTheme(value)}
            title={value === "system" ? "Follow your device setting" : `${label} theme`}
          >
            <Icon aria-hidden="true" />
            <span>{label}</span>
          </button>
        ))}
      </div>
    </div>
  );
};

export default ThemeSwitch;
