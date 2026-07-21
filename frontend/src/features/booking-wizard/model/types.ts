export type BookingDraft = { //выносим тип стора в отдельный файл, чтобы не смешивать логику
    masterId?: string,
    servicesId: string[],
    date?: string 
    time?: string,
}