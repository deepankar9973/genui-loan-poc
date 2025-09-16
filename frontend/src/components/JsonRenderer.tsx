"use client";

import { Heading } from './ui/heading';
import { LoanSlider } from './ui/loan-slider';
import { ActionButton } from './ui/action-button';
import { Input } from './ui/input';
import { ExpensePieChart } from './ui/charts/ExpensePieChart';
import { MetricsCards } from './ui/metrics/MetricsCards';
import { DetailedTable } from './ui/tables/DetailedTable';
import { ExpenseSummary } from './ui/expense-summary/ExpenseSummary';

// Base interfaces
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

// Expense related interfaces
interface ExpenseData {
  category: string;
  amount: number;
  percentage: number;
}

interface Metric {
  label: string;
  value: string;
  description?: string;
}

interface ExpensePieChartProps {
  data: ExpenseData[];
  title?: string;
}

interface MetricsCardsProps {
  metrics: Metric[];
}

interface DetailedTableProps {
  data: ExpenseData[];
  title?: string;
}

interface ExpenseSummaryProps {
  data: ExpenseData[];
  total: number;
}

// Component map with all components
const componentMap = {
  'Page': ({ children, theme }: PageProps) => (
    <div className={`w-full max-w-4xl mx-auto space-y-6 ${theme?.bg} ${theme?.text} p-6`}>
      {children}
    </div>
  ),
  'Heading': (props: HeadingProps) => <Heading {...props} />,
  'Slider': (props: SliderProps) => <LoanSlider {...props} />,
  'Input': (props: InputProps) => <Input {...props} />,
  'Button': (props: ButtonProps) => <ActionButton {...props} />,
  'PieChart': (props: ExpensePieChartProps) => <ExpensePieChart {...props} />,
  'MetricsCards': (props: MetricsCardsProps) => <MetricsCards {...props} />,
  'Table': (props: DetailedTableProps) => <DetailedTable {...props} />,
  'ExpenseSummary': (props: ExpenseSummaryProps) => <ExpenseSummary {...props} />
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
  if (!config) {
    console.warn('No config provided');
    return null;
  }

  const Component = componentMap[config.name];
  
  if (!Component) {
    console.warn(`Component "${config.name}" not found in componentMap. Available: ${Object.keys(componentMap).join(', ')}`);
    return null;
  }

  const children = config.props?.children?.map((child: ComponentConfig, index: number) => (
    <JsonRenderer key={index} config={child} />
  ));

  if (config.name === 'Page') {
    return <Component {...config.props}>{children}</Component>;
  }

  const { children: _, ...props } = config.props;
  
  const enhancedProps = {
    ...props,
    ...(config.name === 'Slider' && {
      onChange: (value: number) => {
        console.log('Slider value changed:', value);
      }
    }),
    ...(config.name === 'Input' && {
      onChange: (value: number) => {
        console.log('Input value changed:', value);
      }
    }),
    ...(config.name === 'Button' && {
      onClick: () => {
        console.log('Button clicked');
      }
    })
  };
  
  return <Component {...(enhancedProps as any)} />;
};