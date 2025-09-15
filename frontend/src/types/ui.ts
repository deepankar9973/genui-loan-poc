import { ReactNode } from 'react';

export interface HeadingProps {
  level: number;
  text: string;
}

export interface SliderProps {
  id: string;
  label: string;
  min: number;
  max: number;
  step: number;
  defaultValue: number;
  unit: string;
}

export interface ButtonProps {
  text: string;
  variant: 'primary' | 'secondary';
}

export interface PageProps {
  children: ReactNode;
}

export type Components = {
  Page: React.FC<PageProps>;
  Heading: React.FC<HeadingProps>;
  Slider: React.FC<SliderProps>;
  Button: React.FC<ButtonProps>;
};

export type ComponentType = keyof Components;

interface BaseConfig {
  name: ComponentType;
  props: unknown;
}

export interface PageConfig extends BaseConfig {
  name: 'Page';
  props: PageProps & {
    children: ComponentConfig[];
  };
}

export interface HeadingConfig extends BaseConfig {
  name: 'Heading';
  props: HeadingProps;
}

export interface SliderConfig extends BaseConfig {
  name: 'Slider';
  props: SliderProps;
}

export interface ButtonConfig extends BaseConfig {
  name: 'Button';
  props: ButtonProps;
}

export type ComponentConfig = PageConfig | HeadingConfig | SliderConfig | ButtonConfig;

export interface JsonRendererProps {
  config: ComponentConfig;
}