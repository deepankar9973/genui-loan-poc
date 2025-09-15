interface ButtonProps {
    text: string;
    variant: 'primary' | 'secondary';
  }
  
  export const ActionButton = ({ text, variant }: ButtonProps) => {
    const baseStyles = "px-4 py-2 rounded font-medium w-full";
    const variantStyles = variant === 'primary' 
      ? "bg-blue-600 text-white hover:bg-blue-700"
      : "bg-gray-200 text-gray-800 hover:bg-gray-300";
  
    return (
      <button className={`${baseStyles} ${variantStyles}`}>
        {text}
      </button>
    );
  };