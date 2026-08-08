export type ContactChannelType = 'telegram' | 'max' | 'vk'

export type ContactChannel = {
    svgLink: string
    label: string;
    type: ContactChannelType;
    url: string;
}