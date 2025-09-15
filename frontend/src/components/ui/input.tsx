"use client";

import { useState } from 'react';

interface InputProps {
  id: string;
  label: string;
  type: string;
  min?: number;
  max?: number;
  defaultValue?: number;
  unit?: string;
  theme?: 'light' | 'dark';
  onChange?: (value: number) => void;
}

export const Input = ({
  id,
  label,
  type,
  min,
  max,
  defaultValue,
  unit,
  theme = 'light',
  onChange
}: InputProps) => {
  const [value, setValue] = useState(defaultValue);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const newValue = Number(e.target.value);
    setValue(newValue);
    onChange?.(newValue);
  };

  const themeClasses = theme === 'dark' 
    ? 'bg-gray-800 text-white border-gray-700' 
    : 'bg-white text-gray-900 border-gray-300';

  return (
    <div className="w-full">
      <label htmlFor={id} className="block text-sm font-medium mb-2">
        {label}
      </label>
      <div className="relative">
        {unit && (
          <span className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500">
            {unit}
          </span>
        )}
        <input
          type={type}
          id={id}
          min={min}
          max={max}
          value={value}
          onChange={handleChange}
          className={`w-full px-3 py-2 rounded-lg border ${themeClasses} ${
            unit ? 'pl-7' : ''
          }`}
        />
      </div>
    </div>
  );
};