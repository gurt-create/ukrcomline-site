import data from '../data/site.json';
export const site = {
  ...data,
  phoneHref: '+' + data.phone.replace(/\D/g, ''),
  nav: [
    { href: '/catalog/', label: 'Каталог продукції' },
    { href: '/about/', label: 'Про компанію' },
    { href: '/install-examples/', label: 'Приклади монтажу' },
    { href: '/docs/', label: 'Документація' },
    { href: '/contacts/', label: 'Контакти' },
  ],
};
export const telHref = (phone: string) => '+' + phone.replace(/\D/g, '');
