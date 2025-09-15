"use client";

import { useState } from "react";

interface SliderProps {
  id: string;
  label: string;
  min: number;
  max: number;
  step: number;
  defaultValue: number;
  unit: string;
  onChange?: (value: number) => void;
}

export const LoanSlider = ({
  id,
  label,
  min,
  max,
  step,
  defaultValue,
  unit,
  onChange
}: SliderProps) => {
  const [value, setValue] = useState(defaultValue);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const newValue = Number(e.target.value);
    setValue(newValue);
    onChange?.(newValue);
  };

  return (
    <div className="w-full">
      <label htmlFor={id} className="block text-sm font-medium mb-2">
        {label}
      </label>
      <div className="flex items-center gap-4">
        <input
          type="range"
          id={id}
          min={min}
          max={max}
          step={step}
          value={value}
          onChange={handleChange}
          className="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer"
        />
        <span className="text-sm font-medium text-gray-900">
          {unit}{value.toLocaleString()}
        </span>
      </div>
    </div>
  );
};