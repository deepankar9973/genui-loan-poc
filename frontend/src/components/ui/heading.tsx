export interface HeadingProps {
    level: number;
    text: string;
  }
  
  export const Heading = ({ level, text }: { level: number; text: string }) => {
    const baseStyles = "font-bold tracking-tight";
    const styles = {
      1: "text-4xl mb-8",
      2: "text-3xl mb-6",
      3: "text-2xl mb-4",
      4: "text-xl mb-3",
    };
  
    const Tag = `h${level}` as keyof JSX.IntrinsicElements;
    
    return (
      <Tag className={`${baseStyles} ${styles[level as keyof typeof styles]}`}>
        {text}
      </Tag>
    );
  };