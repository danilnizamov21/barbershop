import type { ContactChannel } from "../../entities/contact-channel/model"
import LinkButton from "../../shared/ui/LinkButton"
type Props = {channel: ContactChannel}
const ContactLinkIntem = ({channel}: Props) => {
  return (
    <LinkButton variant={'neutral'} href={channel.url} iconUrl={channel.svgLink}>{channel.label}</LinkButton>
  )
}

export default ContactLinkIntem