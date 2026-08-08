import BookingMenuItem from "./BookingMenuItem"

const MENU_ITEMS = [
    {type: 'master', menuIconPath: './masterSelectionIcon.svg', linkTo: '/menu/master', label: 'Мастера'},
    {type: 'service', menuIconPath: './serviceSelectionIcon.svg', linkTo: '/menu/service', label: 'Услуги'},
] 

const BookingMenuList = () => {
  return (
    <div className="flex flex-col gap-2">
        {MENU_ITEMS.map((item) => {
            return (
                <BookingMenuItem key={item.type} label={item.label} linkTo={item.linkTo} menuIconPath={item.menuIconPath} />
            )
        })}
    </div>
  )
}

export default BookingMenuList