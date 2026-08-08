import type { AnchorHTMLAttributes} from "react"
import { cn } from "../lib/cn"
import { buttonVariants } from "./button.variants"
import type { VariantProps } from "class-variance-authority"
type IconSource = {
  iconUrl: string
}
type Props = AnchorHTMLAttributes<HTMLAnchorElement> & VariantProps<typeof buttonVariants> & IconSource

const LinkButton = ({ variant, className, iconUrl, children, ...rest }: Props) => {
  return (
    <a className={cn(buttonVariants({variant}), className)} {...rest}>   
      <div className="pl-[10px]">
        <img src={iconUrl} alt="Icon" className="w-[40px]"/>
      </div>
      <div className="flex w-3/4 h-full justify-center items-center">
        {children}
      </div>
    </a>
  )
}

export default LinkButton