import type { ButtonHTMLAttributes } from "react"
import { cn } from "../lib/cn"
import { buttonVariants } from "./button.variants"
import type { VariantProps } from "class-variance-authority"


type Props = ButtonHTMLAttributes<HTMLButtonElement> & VariantProps<typeof buttonVariants> 
 
const MenuListButton = ({variant, children, className, ...rest}:Props) => {
  return (
    <button className={cn(buttonVariants({ variant }), className)} {...rest}>
        {children}
    </button>
  )
}

export default MenuListButton