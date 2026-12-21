import data from '../data/site.json';
export const site = {
  ...data,
  phoneHref: '+' + data.phone.replace(/\D/g, ''),
};
export const telHref = (phone: string) => '+' + phone.replace(/\D/g, '');
