import { useNavigate } from "react-router"
import type { Master } from "../../entities/master/model"
import { useBookingDraft } from "../../features/booking-wizard/model/useBookingDraft"
import { MastersListItem } from "./MastersListItem"

type Props = {
    masters: Master[]
}
const MastersList = ({masters}: Props) => {
    const setMaster = useBookingDraft((state) => state.setMaster)
    const navigate = useNavigate()

    const handleSelect = (masterId: string) => {
        setMaster(masterId)
        navigate('/user/masters/services')
    }

  return (
    <div className="flex flex-col gap-2">
        {masters.map((item) => {
            return (
                <MastersListItem key={item.id} name={item.name} surname={item.surname} onSelect={() => handleSelect(item.id)}/>
            )
        })}
    </div>
  )
}

export default MastersList