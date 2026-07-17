import type { ButtonHTMLAttributes } from "react"

type Props = ButtonHTMLAttributes<HTMLButtonElement>

const BackButton = ({...rest}: Props) => {
  return (
    <button className="cursor-pointer" {...rest}>
        <img src="./backButton.svg" alt="Кнопка 'вернуться'"/>
    </button>
  )
}

export default BackButton