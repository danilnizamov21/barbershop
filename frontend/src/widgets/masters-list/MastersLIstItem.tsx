import MenuListButton from "../../shared/ui/MenuListButton";

type Props = {
    name: string
    surname: string
    onSelect: () => void
}

export const MastersListItem = ({name, onSelect, surname}: Props) => {
    return (
        <MenuListButton variant={'masterButton'} onClick={onSelect}>
            <p className="font-gothamprolight">{name} {surname}</p>
            <img src="/masterBackButton.svg" alt="Кпопка 'вернуться'" />
        </MenuListButton>
    )
}

