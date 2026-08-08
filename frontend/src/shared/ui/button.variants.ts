import { cva } from 'class-variance-authority';

export const buttonVariants = cva(
  'inline-flex items-center justify-center gap-2 w-90 h-14 rounded-2xl font-helveticaregular disabled:opacity-50 disabled:pointer-events-none hover: duration-300',
  {
    variants: {
      variant: {
        primary: 'bg-buttonblue text-white hover:bg-sky-700 cursor-pointer',
        neutral: 'flex cursor-pointer bg-buttongray font-interregular hover:bg-gray-300 justify-start text-textblack',
        selection: 'bg-selectionmenublue w-100 flex text-white cursor-pointer justify-between px-[1rem] hover:bg-sky-800',
        masterButton: 'flex items-center justify-between w-100 cursor-pointer shadow-[0px_4px_4px_0px_rgba(0,0,0,0.25)] px-[1rem] text-base'
      },
    },
    defaultVariants: { variant: 'neutral' },
  }
);