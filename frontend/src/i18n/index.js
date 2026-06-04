import am from './am.json';
import en from './en.json';

const catalogs = { am, en };

export function createT(lang) {
  const catalog = catalogs[lang] || catalogs.am;

  return function t(key) {
    const parts = key.split('.');
    let node = catalog;
    for (const part of parts) {
      node = node?.[part];
      if (node === undefined) return key;
    }
    return typeof node === 'string' ? node : key;
  };
}

export const defaultLang = 'am';
