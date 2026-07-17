import MenuListButton from "../../shared/ui/MenuListButton"
import { useNavigate } from "react-router"

type Props = {
    menuIconPath: string,
    linkTo: string,
    label: string
}

const BookingMenuItem = ({menuIconPath, linkTo, label}: Props) => {
    const navigate = useNavigate()

  return (
    <MenuListButton variant={'selection'} onClick={() => navigate(linkTo)}>
        <div className="flex items-center gap-3">
            <img src={menuIconPath} className="h-8 w-8"/>
            <p className="font-text-gothamprolight">{label}</p>
        </div>
        <div>
            <img src="./forwardArrow.svg" alt="" className="h-5 w-5"/>
        </div>
    </MenuListButton>
  )
}

export default BookingMenuItem