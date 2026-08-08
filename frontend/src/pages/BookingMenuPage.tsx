import BookingMenuList from "../widgets/booking-menu-list/BookingMenuList"
import WizardLayout from "../widgets/wizard-layout/WizardLayout"

const BookingMenuPage = () => {
  return (
    <>
        <WizardLayout backTo={-1} title={'Выбор услуг'}/>
        <BookingMenuList/>
    </>
  )
}

export default BookingMenuPage