import Button from '../../shared/ui/Button'
import { useNavigate } from 'react-router'
const BookingCta = () => {
    const navigate = useNavigate()
  return (
    <div className="w-screen flex items-center flex-col gap-1">
        <p className='font-helveticalight text-sm'>Добро пожаловать на нашу страницу, запишитесь онлайн:</p>
        <Button variant={'primary'} onClick={() => navigate('/menu')}>Записаться онлайн</Button>
    </div>
  )
}

export default BookingCta