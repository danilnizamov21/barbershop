import {useQuery} from '@tanstack/react-query'
import { masterApi } from './masterApi'
export const  useMasters = () => {
    return useQuery(
        {
            queryKey: ['masters'],
            queryFn: masterApi.getAllMasters
        }
    )
}