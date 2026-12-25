# Vigília TD — notas de desenvolvimento

## Jogo

- A campanha tem três mapas de 15 ondas. Os Jardins do Eclipse juntam trechos perto das curvas. A Doca dos Sinos favorece alcance e perfuração. O Santuário da Brasa divide a entrada em duas rotas que convergem perto da base.
- O desenho dos caminhos e a validação do posicionamento usam os mesmos pontos. A posição é livre. A margem da estrada e a distância entre unidades impedem sobreposição.
- Cada unidade colocada tem seus próprios atributos, dano registrado, abates, prioridade e três melhorias lineares. O Index mostra as quatro formas, a passiva e os ataques antes da compra. A prioridade muda entre primeiro, último, forte e próximo.
- Sasuke, Itachi e Mina estão sempre disponíveis no início. O Sasuke passa de corte a Katon, Chidori e Susanoo. O Itachi passa de lâminas a corvos, chamas negras e selo ilusório. As demais fichas combinam silhuetas, cores, armas, passivas e sequências próprias.
- O movimento usa passos fixos. Impacto visual e dano normal preservam a marcha do inimigo. Efeitos de lentidão têm duração própria. A onda paga uma vez, depois que todos os inimigos e divisões foram resolvidos.
- O elenco fica num perfil salvo localmente. O time aceita até seis unidades. Uma colocação custa moedas da partida. Invocar usa fichas ganhas com progresso e vitórias. Duplicatas viram fragmentos, que também permitem escolher diretamente uma unidade. O portal mostra chances e os contadores de garantia.
- O modo de 100× limita o tempo de simulação por quadro e reduz efeitos. A taxa efetiva depende do aparelho quando o limite é atingido. As opções do menu são 1×, 2×, 3×, 5×, 10× e 100×.

## Implementação

HTML5, Canvas 2D e JavaScript, com o jogo offline dentro do WebView do APK Android. O motor é independente do desenho, de forma que o robô consegue rodar campanhas completas. O Index, as melhorias e o portal reaproveitam as mesmas fichas que o motor usa em combate. O APK aceita rotação e o layout horizontal encurta a barra para dar mais espaço ao mapa.

## Lições do teste

- No balanceamento inicial, o time garantido perdia antes do fim dos mapas. Ajustar renda entre ondas e recarga das formas avançadas abriu caminhos de vitória sem exigir invocação.
- Gastar toda a renda em novas torres pode perder para o chefe final. Na simulação do terceiro mapa, priorizar melhorias nas primeiras unidades permitiu vencer com o time inicial e oito vidas restantes.
- A campanha foi simulada com o time inicial e composições alternativas. A validação do portal passou por 24 mil invocações com sementes diferentes. Também foram conferidas as 40 fichas e as 160 formas iniciais e avançadas.
- Os arquivos empacotados foram verificados em navegador com toque simulado. O teste em Android físico e a medição de FPS em aparelhos reais ficam pendentes.
