import { contactChannels } from '../../entities/contact-channel/contactChannels'
import ContactLinkIntem from './ContactLinkIntem'
const ContactLinkList = () => {
  return (
    <div className='w-3/4 flex flex-col items-center gap-3'>
        {contactChannels.map((channel) => {
            return <ContactLinkIntem key={channel.type} channel={channel}/>
        })}
    </div>
  )
}

export default ContactLinkList