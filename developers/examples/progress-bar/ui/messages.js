// The plugin's own translations: the host tells the frame the user's
// language (dx.locale) and it picks the closest one with dx.pickLocale().
// A JS module, not JSON: the sandbox CSP allows scripts from the host but
// no fetch().
export const catalogs = {
  en: {
    label: 'Label',
    percent: 'Done (%)',
    untitled: 'Progress',
    done: '{percent} done',
    save: 'Save',
    saved: 'Saved',
    failed: 'Not saved: {code}',
  },
  de: {
    label: 'Bezeichnung',
    percent: 'Erledigt (%)',
    untitled: 'Fortschritt',
    done: '{percent} erledigt',
    save: 'Speichern',
    saved: 'Gespeichert',
    failed: 'Nicht gespeichert: {code}',
  },
};
