import type { BookingDraft } from "./types";
import { create } from "zustand";

type BookingDraftStore = {
    draft: BookingDraft;
    setMaster: (masterId: string) => void;
    reset: () => void
}

const initialDraft: BookingDraft = {
    servicesId: [],
}

export const useBookingDraft = create<BookingDraftStore>((set) => ({ // создание стора Zustand и метод для обновления мастера
    draft: initialDraft,
    setMaster: (masterId) => {
        set((state) => ({
            draft: {...state.draft, masterId}
        }))
    },
    reset: () => set({draft: initialDraft})  
})) 