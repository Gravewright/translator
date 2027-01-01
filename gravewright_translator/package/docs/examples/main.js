// Copy messages.json to locales/messages.json in your own module package.
export default {
  async setup(api) {
    api.i18n.register(await api.assets.json('locales/messages.json'));
    api.sheet.addSection((root, { actor }) => {
      root.setAttribute('translate', 'no');
      const heading = document.createElement('h2');
      const greeting = document.createElement('p');
      root.replaceChildren(heading, greeting);
      const render = () => {
        heading.textContent = api.t('sheet.title');
        greeting.textContent = api.t('sheet.greeting', { name: actor?.name || 'Arin' });
      };
      render();
      return api.i18n.onChange(render);
    }, { title: api.t('sheet.title') });
  },
};
