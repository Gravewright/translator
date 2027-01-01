# Histórico

## 0.2.1 — 2027-01-01

- 6.789 entradas por idioma, com 142 mensagens novas para andares, aberturas,
  escadas automáticas, alinhamento, transferências, conversão e validações.
- Estados da API atual de módulos, falhas ao iniciar e remoção de dados traduzidos.
- Revisões de espanhol da versão 0.2.0 preservadas; ajuste gramatical em uma mensagem
  de carregamento de cena em português.
- Entrada e exemplos atualizados para `setup(api)`, `api.t` e `api.i18n`; sem
  registro de superfícies ou contextos da API anterior.
- As novas ferramentas pertencem ao VTT 0.6.1. O Translator fornece idiomas e não
  instala essas ferramentas nem atualiza o host.


## 0.2.0

- 201 novas entradas por idioma, totalizando 6.647.
- Novidades do Gravewright VTT 0.5.0: grades hexagonais, regiões, pontos de
  interesse, exploração, viagem, encontros, terreno automático, mapas dentro de
  mapas, mercadores, baús de tesouro e drops de criaturas.
- Erros do servidor que uma pessoa pode provocar nessas ferramentas. Erros que só
  um comando malformado gera continuam em inglês.
- Nenhuma tradução existente mudou.

Este pacote também funciona em versões anteriores do VTT, mas os controles novos
pertencem à 0.5.0.

## 0.1.8

- 368 novas entradas por idioma, totalizando 6.446.
- Textos que o Gravewright VTT até a 0.4.5 traduzia por conta própria: instalação
  de pacotes, privacidade, temas, atualizações, iluminação da cena e controles de
  tokens. O VTT passa a trazer só inglês; os demais idiomas vêm de pacotes.
- Novidades do VTT 0.4.6: marcador de morte, proteção de tokens fora da visão e
  tabelas com resultado só para o mestre e a lista do que uma atualização quebra
  ou muda.
- 224 erros do servidor que uma pessoa pode provocar: permissões, limites,
  conflitos e expressões de dados. Erros que só um comando malformado gera
  continuam em inglês.
- Textos de origem separados quando a mesma palavra pede duas traduções, como
  **Installed** e **Installed packages**.
- 295 traduções em espanhol corrigidas: botões, títulos, filtros, menus e avisos que
  tinham sentido errado ou perdiam parte da frase.
- **NPC** em português; **PNJ** continua em espanhol.
- O extrator também lê textos dentro de expressões de template.

Este pacote também funciona em versões anteriores do VTT, que mantêm uma cópia
própria de parte dos textos.

## 0.1.7

- 6.078 entradas por idioma, com as mesmas chaves e parâmetros em inglês,
  português do Brasil e espanhol.
- Traduções das novidades do Gravewright VTT 0.4.5: permissões de relógios,
  pistas e mapas mentais, seleção de edição do sistema e avisos de atualização
  de módulos e sistemas.
- Botão de apresentação: **Show Players** em inglês, **Revelar** em português e
  **Mostrar a los jugadores** em espanhol.
- Terminologia de combate revisada em português e espanhol.
- Resumos de rotas de tokens, economia de distância, unidades e seleção de rota.
- Traduções ausentes de instalação de pacotes, progresso de atualização e
  controles de mapa; revisão de diagnósticos ainda em inglês no espanhol.
- Inventário e revisões de autoria sincronizados para reconstruções sem perdas.

O VTT 0.4.5 consulta o Translator no gerenciador de pacotes, na janela de
atualização, nos controles de tokens e no painel de combate. Traduções próprias de
sistemas e módulos continuam em seus pacotes. Instalar este pacote não atualiza o VTT.

## 0.1.6

Os catálogos passam a conter 5.996 entradas por idioma, com 175 novas
frases-fonte do host. Incluem amostras de paredes, treino, refino, progresso,
erros, arquitetura, memória das áreas exploradas, restrição de movimento do
mestre e controles recentes da mesa. O inventário e as revisões de autoria
acompanham os catálogos. Os controles novos pertencem ao VTT 0.4.3; o pacote de idiomas não atualiza o host.

## 0.1.5

- Sincronização dos textos revisados do host até o VTT 0.4.1: 2.132 novas chaves,
  totalizando 5.821 entradas por idioma, além de correções de traduções anteriores.
- Mapas procedurais, salas, spray de objetos, bibliotecas e pacotes de imagens,
  coleções, famílias, favoritos, recentes, miniaturas e painéis recolhíveis.
- Inclusão das traduções revisadas de recursos anteriores que ainda não estavam
  nos catálogos publicados, preservando chaves históricas e parâmetros.
- Fontes de inventário e overrides de autoria sincronizados para manter as
  correções nas próximas reconstruções dos catálogos.

O SDK continua `>=1.0.0 <2.0.0`. Os novos recursos pertencem ao VTT 0.4.1;
este pacote só fornece traduções e documentação, sem atualizar o host.

## 0.1.4

- 105 novas chaves por idioma, totalizando 3.689 entradas em inglês, português e espanhol.
- Textos para mapas vazios, ativação por jogador, títulos de medições, áreas de
  Objetos Inteligentes, preferências de ponteiros e atalhos configuráveis.
- Traduções para aparência de tokens, ferramentas de produtividade do Map Builder,
  ensaio como jogador e controle de parâmetros de shaders nos Blueprints.
- Preservação de parâmetros nomeados e numéricos e correção do acento em célula.
- Os nomes e títulos autorais são preservados pela integração correspondente no host.

Os novos controles usam as funcionalidades correspondentes do Gravewright VTT
0.3.3. O pacote mantém a compatibilidade com o SDK `>=1.0.0 <2.0.0`; instalar
traduções não adiciona funcionalidades a versões anteriores do host.

## 0.1.3

- 572 entradas adicionadas aos catálogos de inglês, português e espanhol, agora
  com 3.584 chaves iguais por idioma, preservando os 3.012 pares anteriores.
- Sincronização de textos nativos revisados do host para preparação de campanha,
  Map Builder, relógios, pistas, mapas mentais, PDF e referências de diários.
- Rótulos e descrições do painel de visibilidade, incluindo visão completa.
- Preservação de marcadores nomeados e numéricos e dos limites nas mensagens.
- Extração de chamadas `t(...)` e `.t(...)`, inclusive rótulos com parâmetros.

A tradução do título com ícone e das mensagens dinâmicas do painel exige
também a correção correspondente no host; alterar só o catálogo não muda esse código.

## 0.1.2

- Revisão de 258 textos de interface em português e espanhol.
- Catálogos de autoria com 3.012 entradas por idioma e as mesmas chaves.
- Extração ampliada para chamadas de tradução nativas, com caminhos de inventário
  normalizados e exclusão de testes e bibliotecas de terceiros.
- Validação de parâmetros nomeados e numéricos no build.
- Documentação da integração de módulos e sistemas por `context.i18n` e
  `context.api.i18n`, acompanhada de exemplos JavaScript e JSON.
- Guia de uso, referência da API, desenvolvimento e histórico incluídos no ZIP.

A API de integração e as correções do carregamento inicial de idioma, fallback e
proteção de conteúdo dos usuários são mudanças do **host**, preparadas junto com
esta revisão. O ZIP oferece os catálogos e a documentação; sua instalação não
adiciona essas capacidades a versões antigas do VTT. Veja [README.md](README.md).

## 0.1.1

Traduções revisadas para permissões de documentos, compartilhamento, referências
de mapas, controles de janela, atualização e remoção de pacotes e mensagens do
Runner. Compatibilidade com ativação global e preferências pessoais de idioma.

## 0.1.0

Versão inicial dos catálogos de português do Brasil e espanhol, com aplicativo
Django de autoria, build determinístico e distribuição assinada via Marketplace.
