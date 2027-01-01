# API de tradução para módulos e sistemas

## Entrada e disponibilidade

O único contrato de módulos do Gravewright é a API JavaScript recebida por
`setup(api)`. Use `api.i18n` para registrar catálogos próprios e `api.t` para
traduzir sua interface. O Translator fornece os idiomas instaláveis; a API é
implementada pelo VTT. Instalar o pacote de idiomas não atualiza a API do host.

Não importe arquivos internos do Translator nem use globais do host como API de
extensão. Pacotes de módulos e sistemas não executam Python ou Django.

```javascript
export default {
  setup(api) {
    api.i18n.register({
      en: { greeting: 'Welcome, {name}' },
      'pt-BR': { greeting: 'Boas-vindas, {name}' },
      es: { greeting: 'Bienvenido, {name}' },
    });
    api.sheet.addSection((root, { actor }) => {
      root.setAttribute('translate', 'no');
      const render = () => {
        root.textContent = api.t('greeting', { name: actor?.name || 'Arin' });
      };
      render();
      return api.i18n.onChange(render);
    });
  },
};
```

O exemplo adiciona uma seção à ficha usando a API pública. A função retornada
cancela a inscrição ao fechar a seção. Rótulos passados a botões, janelas e seções
são exibidos como recebidos: traduza-os antes de registrá-los.

Use `textContent` para textos com parâmetros dos usuários. `t()` retorna uma
string e não faz escape de HTML. `translate="no"` protege a interface do módulo
contra reinterpretar textos ou conteúdo autoral pela tradução legada do DOM.

## Referência

| Membro | Comportamento |
| --- | --- |
| `api.t(key, params = {})` | Traduz e substitui parâmetros; alias do adaptador do módulo. |
| `api.i18n.locale` | Propriedade com o idioma atual, como `pt-BR`. |
| `api.i18n.t(key, params = {})` | Traduz; se a chave não existir, retorna a própria chave. |
| `api.i18n.has(key)` | Indica tradução em algum idioma da cadeia de fallback. |
| `api.i18n.number(value, options = {})` | Formata com `Intl.NumberFormat` no idioma atual. |
| `api.i18n.register(catalogs)` | Registra catálogos e retorna uma função que os remove. |
| `api.i18n.onChange(handler)` | Inscreve `handler(locale)` e retorna uma função de cancelamento. |

### Chaves, parâmetros e fallback

A busca tenta o idioma exato, o idioma base, o inglês e, por último, a chave:
`pt-BR → pt → en → key`. Catálogos pertencem ao ID do módulo. Não procuram textos
privados de outro módulo nem mensagens nativas do host.

Chaves podem ser IDs estáveis como `sheet.title`. Parâmetros aceitam nomes
(`{name}`, `{actor.name}`) e índices (`{0}`). Um nome com ponto é uma chave literal
do objeto; não há navegação de propriedades. Valores viram strings, sem ICU,
pluralização automática ou avaliação de código. Marcadores ausentes permanecem
no texto.

```javascript
api.t('greeting', { name: 'Arin' });
api.t('total', { 0: api.i18n.number(1200) });
api.i18n.number(0.25, { style: 'percent' });
```

### Catálogos e arquivos

`register()` recebe um objeto `idioma → mensagens`. `en` é obrigatório; outros
idiomas podem ser parciais. Cada chave traduzida deve existir em inglês e ter
exatamente os mesmos marcadores, inclusive as repetições.

São aceitos códigos com 2 ou 3 letras minúsculas e subtags alfanuméricas de 2 a 8
caracteres, como `en`, `pt-BR` e `es`. Use a grafia informada pelo host.

Cada registro aceita até 15.000 entradas somadas entre idiomas, com chaves e
textos não vazios de até 12.000 caracteres. Arrays ou traduções não textuais são
rejeitados. A validação acontece antes do registro; os dados são copiados.

```javascript
export default {
  async setup(api) {
    api.i18n.register(await api.assets.json('locales/messages.json'));
  },
};
```

Inclua o JSON no pacote; o leitor de assets não exige HTTP externo. Veja
[examples/messages.json](examples/messages.json) e o
[exemplo completo](examples/main.js). Esse catálogo privado é diferente de
`manifest.locales`, que declara idiomas instaláveis com mensagens por frase-fonte.

### Ciclo de vida

Registre traduções compartilhadas em `setup(api)`. Elas são removidas quando o
módulo encerra, junto aos listeners associados à API. A entrada pode ser
assíncrona e deve concluir em até 15 segundos. O host cancela `api.signal` ao
encerrar o módulo; use `api.onStop(fn)` para recursos externos à API, como timers.

Vários registros do mesmo módulo podem coexistir. Em cada idioma, o mais recente
tem prioridade; removê-lo restaura o anterior. Uma tradução específica de idioma
tem prioridade sobre uma entrada em inglês de registro mais recente.

`onChange()` não executa imediatamente: renderize primeiro e depois inscreva o
handler. Ao fechar uma seção, devolva sua função de cancelamento. A troca de
idioma nas preferências recarrega a página; não dependa de evento antes da navegação.

### Erros

Trate `error.code`, não o texto de uma mensagem. Registro inválido, chave não
textual e handler inválido falham com `invalid_data`. Usar o adaptador após o
encerramento falha com `stale_context`. Opções inválidas de `Intl.NumberFormat`
podem gerar os erros nativos desse recurso.

## Verificação

Teste inglês, português e espanhol, chaves ausentes, marcadores, números, nomes
autorais, reabertura de seções e desativação do módulo. Verifique a interface sem
Translator e com outro módulo usando as mesmas chaves. Traduza a interface;
preserve documentos, regras, nomes e outros conteúdos dos usuários.
