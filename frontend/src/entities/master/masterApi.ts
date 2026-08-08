import type { Master } from "./model";

export const masterApi = {
    getAllMasters: async():Promise<Master[]> => {
        const response = await fetch('/user/get_all_masters')
        if (!response.ok){
            throw new Error('Не удалось получить список мастеров')
        }
        return response.json()
    }
}