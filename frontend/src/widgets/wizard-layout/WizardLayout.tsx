import { useNavigate } from 'react-router'
import BackButton from '../../shared/ui/BackButton'

type Props = {
    backTo: -1,
    title: string
}

const WizardLayout = ({backTo, title}:Props) => {
    const navigate = useNavigate()
  return (
    <div className="w-screen mb-[2rem] flex flex-row items-center drop-shadow-md bg-gray h-1/10 rounded-lg pl-[2rem] md:w-2/4 lg:w-2/6">
        <BackButton onClick = {() => navigate(backTo)}/>
        <div className='w-full text-center'>
            <p className='text-gothamprolight text-xl'>{title}</p>
        </div>
    </div>
  )
}

export default WizardLayout