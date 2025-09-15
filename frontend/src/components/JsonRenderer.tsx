"use client";

import { Heading } from './ui/heading';
import { LoanSlider } from './ui/loan-slider';
import { ActionButton } from './ui/action-button';
import { Input } from './ui/input';

// Define strict types for props
interface PageProps {
  children: React.ReactNode;
  theme?: {
    bg: string;
    text: string;
  };
}

interface HeadingProps {
  level: number;
  text: string;
}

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

interface ButtonProps {
  text: string;
  variant: 'primary' | 'secondary';
  onClick?: () => void;
}

// Create a strict component map
const componentMap = {
  'Page': ({ children, theme }: PageProps) => (
    <div className={`w-full max-w-2xl mx-auto space-y-6 ${theme?.bg} ${theme?.text} p-6 rounded-lg`}>
      {children}
    </div>
  ),
  'Heading': (props: HeadingProps) => <Heading {...props} />,
  'Slider': (props: SliderProps) => <LoanSlider {...props} />,
  'Input': (props: InputProps) => <Input {...props} />,
  'Button': (props: ButtonProps) => <ActionButton {...props} />
} as const;

type ComponentName = keyof typeof componentMap;

interface ComponentConfig {
  name: ComponentName;
  props: any;
  children?: ComponentConfig[];
}

interface JsonRendererProps {
  config: ComponentConfig;
}

export const JsonRenderer = ({ config }: JsonRendererProps) => {
  console.log('JsonRenderer received config:', config);
  console.log('Component name:', config.name);
  console.log('Props:', config.props);
  console.log('Available components:', Object.keys(componentMap));

  if (!config) {
    console.warn('No config provided');
    return null;
  }

  // Get the component from the map
  const Component = componentMap[config.name];
  
  if (!Component) {
    console.warn(`Component "${config.name}" not found in componentMap. Available: ${Object.keys(componentMap).join(', ')}`);
    return null;
  }

  // Handle children recursively
  const children = config.props?.children?.map((child: ComponentConfig, index: number) => (
    <JsonRenderer key={index} config={child} />
  ));

  // Special handling for Page component
  if (config.name === 'Page') {
    return <Component {...config.props}>{children}</Component>;
  }

  // For other components, spread props without children and add event handlers
  const { children: _, ...props } = config.props;
  console.log(`Rendering ${config.name} with props:`, props);
  
  // Add event handlers based on component type
  const enhancedProps = {
    ...props,
    ...(config.name === 'Slider' && {
      onChange: (value: number) => {
        console.log('Slider value changed:', value);
        // You can add EMI calculation here
      }
    }),
    ...(config.name === 'Input' && {
      onChange: (value: number) => {
        console.log('Input value changed:', value);
        // You can add EMI calculation here
      }
    }),
    ...(config.name === 'Button' && {
      onClick: () => {
        console.log('Button clicked');
        // You can add form submission logic here
      }
    })
  };
  
  // Type assertion to handle the props correctly
  return <Component {...(enhancedProps as any)} />;
};