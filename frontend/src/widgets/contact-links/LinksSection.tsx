import Button from '../../shared/ui/Button'
import BookingCta from '../booking-cta/BookingCta'
import ContactLinkList from './ContactLinkList'
import { useNavigate } from 'react-router'



const LinksSection = () => {
  return (
    <div className="flex-grow w-screen flex items-center flex-col pt-[1.5rem] pb-[1.5rem] gap-[1rem]">
        <BookingCta/>
        <div className="w-screen flex items-center flex-col gap-1">
          <p className='font-interlight text-sm'>Связаться с нами:</p>
          <div className='w-3/4 flex flex-col items-center gap-1'>
            <ContactLinkList/>
          </div>
        </div>
    </div>
  )
}

export default LinksSection