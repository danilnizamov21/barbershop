import MastersList from "../widgets/masters-list/MastersList"
import WizardLayout from "../widgets/wizard-layout/WizardLayout"
import { useMasters } from "../entities/master/useMasters"
const MastersPage = () => {

  const {data, isLoading, isError} = useMasters()
  console.log({ data, isLoading, isError })
  
  return (
    <>
        <WizardLayout backTo={-1} title="Выбор мастера"/>
        <MastersList masters={data ?? []}/>
        {isLoading && <p className="font-gothamprolight">Идёт загрузка...</p>}
        {isError && <p className="font-gothamprolight">Упс...ошибочка вышла!</p>}
    </>
    
  )
}

export default MastersPage