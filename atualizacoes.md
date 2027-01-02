# Atualizacoes

## 31/12/2026 — Depot Natalino para houses (#950)

- O novo Depot Natalino (SID 28119, CID 27166, sprite 359063) usa a arte de 32 × 32 px do baú 27997, conferida pixel a pixel. A referência 14175 forneceu bloqueio, elevação de 8 px e grupo comum. O depot é fixo, sem container, rotação ou alwaysOnTop, com forceSerialize 1.
- O Baú de Presente Natalino (27997/27112) mantém os 15 espaços. A descrição explica como convertê-lo após esvaziar. O pacote 28104/10211 recebeu o nome Pacote do Depot Natalino e novas instruções. O catálogo o identifica pelo nome e SID e mantém o CID compartilhado 10211 associado a BathTub Package (11122). Os objetos fixos ficam fora do catálogo de itens coletáveis.
- Backup 20261231-044203-126657. Simulação, importação e validação profunda aprovadas. Permanecem as 50 lacunas de SID anteriores. Mapa oficial preservado, 37 destinos verificados, RARs testados e referência SPR confirmada no RME. PNGs e manifesto em importados/depot-natalino-950-20261231/. Relatórios em reports/*depot-natalino-950-20261231.json e reports/validation-before-wiki950-depot-20261231.json.

## 31/12/2026 — Mapa oficial das 03h12, spawns e música do Homem Misterioso

- O mapa recebeu ajustes em 203 posições de Z5 a Z9, com 32 posições novas e nenhuma removida. O total passou para 9.043.572 posições. As flags de proteção, vínculos de casas e metadados permaneceram iguais. Conferir em Z6 os bloqueadores sem piso em (987, 491) e X 1533 de Y 585 a 596.
- O servidor ganhou 205 pontos de spawn e perdeu 2 de Dirt Pugilist. O saldo de 203 inclui 104 Fang Shinobi, 60 Dirt Swordsman, 28 Dirt Pugilist e 11 Cursed puppet. Os 205 pontos novos têm piso sem bloqueio sólido, fora de PZ e casas, sem sobreposição.
- A região misterioso-music no XML do servidor ativa a música do Homem Misterioso em Z8. A máscara cobre os 919 pisos sem bloqueio sólido da instância. O mesmo áudio já existe no PC e no mobile.
- Os três ZIPs e o RAR do Studio contêm somente o OTBM oficial de SHA-256 a0cd9318bd010b38d748563327c18a90fc8ad5e4ea37d81b324c5c8a245f8ded. Backup 20261231-033013-499861. A validação profunda, os 37 destinos e a referência SPR do RME passaram. Os hashes estão em reports/archives-mapa-20261231-a0cd9318.json.

## 29/12/2026 — Mapa oficial das 02h28 e spawns de Takeshi e Ryuji

- O mapa do servidor perdeu o item 5361 em (882, 474, 6) e (883, 477, 7). Os 9.043.540 pisos, as flags de proteção e os metadados foram preservados.
- O XML ganhou dois spawns de NPCs. Takeshi fica em (882, 476, 6) e Ryuji em (883, 477, 7). Os dois pontos têm o piso 11721 livre, sem sobreposição com outro spawn.
- Os três ZIPs e o RAR do Studio contêm somente o OTBM oficial de SHA-256 421c870792d2ac4afe86c46f65426421b7835ddd8dd12a92b43ca91e0a9c8707. Backup 20261229-023346-032769. A validação profunda, a conferência dos 37 destinos e o teste da referência do RME passaram. Os hashes dos pacotes estão em reports/archives-mapa-20261229-421c8707.json.

## 28/12/2026 — Chakra Pouch da Loja Ninja

- O item 27043 (Client ID 26158) recebeu movable=0 e forceSerialize=1 para bloquear a movimentação e preservar as unidades no piso de houses. Sem realocação de itens existentes.
- A validação profunda e a sincronização confirmaram os 37 destinos e a referência do RME. Apenas o XML mudou. Relatório em reports/sync-runtime-chakra-pouch-27043-20261228-2356.json.

## 28/12/2026 — Mapa oficial das 23h11 e spawn do Dirt Pugilist

- Em relação ao pacote anterior, 3.774 posições foram modificadas e 3 foram adicionadas. O andar 7 concentra 3.750 mudanças, o andar 6 tem 21, o andar 4 tem 5 e o andar 12 tem 1. Nenhum tile foi removido. As flags dos tiles existentes e os metadados do mapa foram preservados.
- Em 3.762 posições, a troca do item 1514 pelo 1515 acrescenta bloqueio de projéteis à propriedade de bloqueio de passagem. A auditoria completa está em `reports/audit-mapa-20261228-c1cf7e03.json`.
- O único spawn alterado entre 14.459 registros foi o Dirt Pugilist de (833, 308, 7) para (831, 307, 7). O novo piso é livre, sem outro spawn no ponto. Mantidos o raio 1, a direção 2 e o intervalo de 60 segundos.
- Os três ZIPs e o RAR do Studio contêm somente `mapanovo.otbm` com SHA-256 `c1cf7e03de2646686af8d54d7f0e9222d8209b6be40d498e37564dd893d0fd69`. Versão de recuperação `20261228-232304-182830`. Validação profunda sem erros, 37 destinos conferidos e verificação do RME aprovada.

## 28/12/2026 — Shuriken de alvo na base de 12 outfits

- Ajustados os deslocamentos nas quatro direções do Electric Hawk (2138), Sand Disaster (2093 e 1018), Duna (2121 e 1014), Tiger (2013 e 1045), Lava Golem (1049), Iwagane Monk (1050), Sai Fighter (2034) e das duas invocações da Tayuya (1358 e 1359). A Bee Boss (1540) manteve a configuração anterior.
- O marcador continua na posição original. Os nomes e as barras acompanham os ajustes onde necessário. Conferidos 736 quadros de repouso e caminhada com as posições aprovadas. Nenhuma mudança de pixels, DAT, SPR, OTB ou colisão.
- A cópia operacional, seu ZIP e o mapa derivado do Studio foram alinhados ao mapa oficial 8c5999f4924f sem editar o servidor. Versão 20261228-213110-268382. Validação profunda, 37 destinos e referência do RME conferidos. Relatórios em `reports/plan-apoio-12-mobs-20261228-2130.json` e `reports/verification-apoio-12-mobs-20261228-2130.json`.

## 28/12/2026 — Bola de rastreamento

- O item 28118 (CID 27165) passou de “Bola de Cristal da Delegacia” para “Bola de rastreamento”. O artigo “uma”, a aparência e a interação do Live Cast foram preservados.
- O catálogo do servidor resolve o novo nome e os dois IDs. A validação profunda passou sem erros. A sincronização atualizou o XML do servidor, do Studio e do RME, conferiu os 37 destinos e preservou os binários e o mapa. A referência SPR do RME confere. Relatórios em `reports/*-bola-rastreamento-28118-20261228.json`.

## 27/12/2026 — Novas Bolas de Cristal e ajustes na área de depósito

- O mapa oficial salvo às 23h49 alterou 77 posições, sendo 4 no andar 4, 18 no andar 6 e 55 no andar 14. As flags de proteção e os metadados do mapa foram preservados.
- O item 28118 (CID 27165) foi colocado em (1805, 1009, 4), (874, 448, 6), (615, 968, 6) e (2443, 829, 14). A estação em (1267, 767, 6) recebeu o quarto bloqueio 1515 (CID 2153). O andar 14 também teve ajustes de piso e bordas na região dos totens de depósito.
- Em teste isolado com a lógica de uso e visibilidade do servidor, a presença do item 1515 nos quatro quadrados de cada base reduziu o uso direto de 12 para 5 posições do perímetro. O servidor pode iniciar caminhada automática nas outras 7. A publicação preserva os bloqueios do mapa oficial.
- Os ZIPs do servidor, NWO-ASSETS e Studio e o RAR do Studio contêm apenas `mapanovo.otbm`, com SHA-256 `fc37f8ce3011d34928a4f8562a4a785b63cf7a26c3cf9bac970e7358c7c0ae8d`. Validação profunda sem erros, com o aviso anterior de 50 lacunas no OTB. Os 37 destinos e a referência do RME foram conferidos.
- Versão de recuperação `20261227-235440-218903`. Auditoria por posição em `reports/audit-final-mapa-20261227-fc37f8.json`.

## 27/12/2026 — Bola de Cristal e mudança de PZ no andar 6

- A versão do servidor salva às 20h54 alterou 71 posições no andar 6. Em 15 delas houve ajustes na área da Bola de Cristal da Delegacia (SID 28118, CID 27165), colocada em X 1267, Y 767. A estação antiga no andar 7 foi preservada.
- Os 56 SQMs de X 1062 a 1069 e Y 535 a 541 perderam a proteção que constava no ZIP anterior. O mapa foi publicado como estava no servidor, sem reaplicar a PZ.
- Os três ZIPs e o RAR do Studio contêm somente `mapanovo.otbm`, com SHA-256 `b2fc610026e9b7f7123d5d98f12260636758027d94122c514259c5ee5345dcef`. A validação profunda passou sem erros, com o aviso anterior de 50 lacunas no OTB. Os 37 destinos e a referência SPR do RME foram conferidos.
- Versão de recuperação `20261227-205729-504282`. A comparação por posição está em `reports/audit-final-mapa-20261227-b2fc61.json`.

## 27/12/2026 — Zona de proteção no andar 6

- O mapa oficial passou a ter PZ nos 56 SQMs de X 1062 a 1069 e Y 535 a 541, em Z 6. A única alteração em cada posição foi a flag de proteção de 0 para 1. Os itens e os metadados do mapa foram preservados.
- A cópia operacional e a do Studio já estavam sincronizadas com o servidor. Os ZIPs dos três repositórios e o RAR do Studio contêm somente mapanovo.otbm, com SHA-256 `5f990845c735e01ae987855fb6c910657d0599e3b1618830f5be8008d2260ead`.
- A validação profunda passou sem erros, com o aviso preexistente de 50 lacunas no OTB. A árvore OTBM está balanceada e a referência SPR do RME confere. Versão de recuperação `20261227-175822-240704` e relatórios em `reports/*-mapa-20261227-5f9908.json`.

## 27/12/2026 — Mist Ring e Chakra Mist Sword na Forja

- O Mist Ring de nível 250 passou de 320 para 400 de ataque base e mantém 300 de penetração. Com 100% de raridade e tier +8, o anel chega a 1.200 de ataque e 460 de penetração. Os anéis existentes mantêm a raridade e o tier.
- A Chakra Mist Sword agora exige 20 unidades de Assassin Knife no lugar de 20 unidades de Assassin's Axe. Os demais materiais, o tempo de 25 minutos e os 200 XP por fabricação continuam iguais.

## 27/12/2026 — Bola de Cristal da Delegacia

- O item 28118 do servidor (27165 no cliente) reúne o aro de 64 × 64 e a bolha original sobre o canto superior esquerdo. A opção B2 usa nove quadros de 96 × 96 a 100 ms. A área transparente acomoda a bolha. O item usa uma única posição no mapa.
- A ação do item 23586 também abre o Live Cast com o novo ID no PC e no mobile. A montagem existente e o mapa continuam intactos. Os bloqueios das quatro posições da montagem antiga pertencem a outros itens e não fazem parte da sprite.
- O NWO-ASSETS conferiu os pixels e o vínculo DAT/OTB. A validação profunda passou com o aviso anterior de 50 lacunas no OTB. Os 37 destinos foram conferidos e a referência SPR do RME passou na verificação. Versão de recuperação `20261227-190706-759803`, manifesto em `importados/delegacia-b2-20261227/manifest.csv` e relatórios em `reports/*-delegacia-b2-20261227.json`.

## 27/12/2026 — Iwa Headband na forja

- A Iwa Headband agora é um material empilhável de raridade Very Rare. A chance-base de obter uma unidade é de 0,5% ao derrotar Iwagane Samurai, Kamizuru Shinobi, Kamizuru Kunoichi, Dirt Pugilist, Dirt Swordsman, Doton Soldier, Doton Warrior, Iwa Shinobi ou Ancient Shinobi.
- A forja usa 20 Iwa Headbands no Iwa Hood e 15 nas Iwa Gloves. A bandana vermelha passou a se chamar Decart Headband e deixou de ser ingrediente dessas receitas. O item antes chamado Biju Nanabi passou a ser a Iwa Headband e perdeu a função de pergaminho.

- O SID 11472 continua no CID 10588 e o SID 27503 no CID 26618. O SPR foi preservado. Versão `20261227-180235-699443`, manifesto `manifests/iwa-headband-20261227-1757.csv` e relatórios `reports/*iwa-headband-20261227-1757.json`.

## 27/12/2026 — Mist Ring da Forja

- O Mist Ring de nível 250 passou de 220 para 320 de ataque base e de 150 para 300 de penetração base. Com 100% de raridade e tier +8, o anel chega a 1.120 de ataque e 460 de penetração.
- A receita permanece igual. Os anéis existentes mantêm a raridade e o tier. O Fire Ring e o Mist Ring de nível 300 continuam com os mesmos atributos.

## 27/12/2026 — Equipamentos de caça

- A Stonewalker Shoes agora exige nível 350, dá 140 de armadura e 10 de velocidade base e recupera 30 de vida e 30 de chakra por segundo. Os bônus de velocidade e regeneração passam a funcionar ao equipar as botas.
- A Prospector Pants agora pode ser equipada nas pernas no nível 350. Ela dá 180 de armadura e recupera 50 de vida por segundo.
- O Iwa Vest obtido em caça exige nível 350 e recupera 60 de vida por segundo, mantendo 335 de armadura. O colete de nível 450 da Forja continua igual.
- O Shadow Hood agora exige nível 250 e dá 140 de armadura base. O Suna Vest e a Anbu Mask exigem nível 100. A Dread Mask exige nível 200.
- As peças que você já possui mantêm a raridade e o tier. Se o seu personagem estiver usando uma peça acima do nível dele, procure-a na Store Inbox ao entrar no jogo.

## 27/12/2026 — Descrições da Bala Doce e da Bengala Doce de Natal

- A Bala Doce (28100) informa +20% de experiência por 30 minutos. A Bengala Doce de Natal (27996) informa 100 HP/s, nível 1 e duração de 10 minutos, conforme a nova cura do servidor. A Candy (6569), que compartilha a aparência da Bala Doce, permanece intacta.
- O NWO-ASSETS validou a base antes e depois da alteração. A sincronização atualizou apenas o items.xml do servidor, do RME e do NWO-STUDIO. Os 37 destinos conferem e a referência do RME passou na verificação. Relatórios em reports/validation-natal-bala-bengala-20261227.json e reports/sync-runtime-natal-bala-bengala-20261227.json.

## 26/12/2026 — Monk Ring e Vitality Pill

- O Monk Ring (SID 14528) voltou a usar o CID 13651 do OTB. Removemos do XML o valor 10595, reservado à Vitality Pill (SID 11479). Atualizamos os três índices do catálogo do servidor sem alterar as propriedades dos itens nem os arquivos DAT, SPR e OTB.
- Incorporamos à base as descrições dos itens 27922, 27997 e 28104 do commit `4e25a403` do servidor. A sincronização conferiu 37 destinos. Apenas as cópias de `items.xml` do servidor, RME e Studio precisaram de atualização.
- O teste offline no PC e no mobile conferiu os textos dos itens com duas ordens de carregamento. A validação profunda passou antes e depois da alteração, com o aviso preexistente de 50 lacunas entre IDs no OTB. Verificação do SPR no RME aprovada. Relatórios em `reports/*-monk-ring-20261226-042949.json`.

## 25/12/2026 — Alçapões no andar 6 e vegetação no andar 8

- Em x 866 e 868, y 441, z 6, os alçapões 3137 substituíram as escadas 432. Ambos os itens permitem descer. A conferência estática das escadas 15159 e da rotina de troca de andar indicou pisos livres na descida em y 442, z 7 e na volta em y 440, z 6.
- No andar 8, a vegetação 10735 saiu de (533, 1308) e (533, 1309) e entrou em (532, 1309). O piso de areia ficou intacto. A comparação de 9.043.537 posições encontrou somente essas cinco mudanças, sem alteração de PZ, casas ou spawns.
- O servidor, o NWO-ASSETS e o Studio compartilham o ZIP de SHA-256 `F7E5B96E119FAA92776B8FE72F6DAF008B7A101FDFBF12EBF4FEC3C1F40AB325`. Os ZIPs e o RAR do Studio contêm apenas `mapanovo.otbm`, de SHA-256 `E96E10EC902358AA88F530286BC9C19C4D1D701C5A3FB5F87605453DFEFF2CD5`.
- Versão de recuperação `20261225-233024-976244` testada. A sincronização conferiu 36 destinos e preservou o `items.xml` do servidor à parte por conter três descrições natalinas mais recentes do commit `4e25a403`. Verificação do SPR no RME aprovada. Validação profunda sem erros, com o aviso anterior de 50 lacunas entre IDs no OTB. Relatórios em `reports/*-mapa-20261225-e96e10.json`.

## 25/12/2026 — Três pisos de escada no andar 5

- O mapa recebeu três pisos de escada entre x 771 e 773, em y 309, z 5. O item 459 do servidor corresponde ao item 469 do cliente. As rampas 26417 do andar 6 já existiam.
- A leitura do mapa, do OTB, do XML e da rotina de troca de andar confirmou pisos livres nos destinos da descida em y 308, z 6 e da subida em y 310, z 5. A verificação foi estática. Não houve outras mudanças no OTBM, nem alterações de spawns ou zonas de proteção.
- O servidor, o NWO-ASSETS e o Studio compartilham o ZIP de SHA-256 `C36709F2C11B79CD8EEA6C86AC868CE7DF231736DB6E20B0115C9783CC4FFD09`. O ZIP e o RAR do Studio contêm apenas `mapanovo.otbm`, de SHA-256 `395AB6F72CA24789C3911C6B3F192A47B3E86F918ED9CFD9E323701085B1A17A`.
- Versão de recuperação `20261225-021258-910031` testada e 37 destinos conferidos. Verificação do SPR no RME aprovada. Validação profunda sem erros, com o aviso anterior de 50 lacunas entre IDs no OTB. Relatórios em `reports/*-mapa-20261225-395ab6.json`.

## 24/12/2026 — Mapa da região de neve e sombras em Sunagakure

- A região da dungeon do Boneco de Neve ganhou 120 posições nos andares 6 e 7. Em relação ao ZIP anterior, outras 26 posições mudaram nos andares 4, 6 e 7. A distribuição de spawns, as zonas de proteção e os vínculos das casas foram preservados.
- O servidor passou a usar sombras de nuvens em duas regiões de Sunagakure e neve no andar 4 da dungeon. Os clientes de PC e mobile já possuem esses efeitos. A publicação do Studio abrange os pacotes do mapa e preserva seu XML de shaders local.
- Cinco posições novas contêm somente sobreposições sem piso-base. O mapa oficial foi mantido com o item 4737 em x 933–934, y 2605, z 6 e o item 14892 em x 932–934, y 2604, z 7. As 120 posições novas estão sem a marcação de PvP.
- O servidor, o NWO-ASSETS e o Studio compartilham o ZIP de SHA-256 `D48C21001CA5E89160C3BFD91B4DB228F23490501DAEB6F6AA164098F1FE2C1F`. O ZIP e o RAR do Studio contêm apenas `mapanovo.otbm`, de SHA-256 `7746F29465D075D5C5CDAEDDE42A61003EF857B40C1D4E628EEF1BE7E703833F`.
- Versão de recuperação `20261224-051505-375533` testada e 37 destinos conferidos. Verificação do SPR no RME aprovada. Validação profunda sem erros, com o aviso anterior de 50 lacunas entre IDs no OTB. Relatórios em `reports/*-mapa-20261224-7746f2.json`.

## 24/12/2026 — Cama Natalina ocupada

- O pacote 28101 mantém as camas vazias 27990/27991 na vertical e 28112/28113 na horizontal. Ao dormir, o servidor escolhe a cabeceira pelo sexo do personagem. Ao acordar, as duas partes voltam ao par vazio da mesma orientação.
- Na vertical, a cabeceira masculina usa SID 27992 e CID 27107, a feminina usa SID 28116 e CID 27163 e a peseira comum usa SID 27993 e CID 27108.
- Na horizontal, a cabeceira masculina usa SID 28114 e CID 27161, a feminina usa SID 28117 e CID 27164 e a peseira comum usa SID 28115 e CID 27162.
- A [conferência visual](export/cama-natalina-ocupada-20261224/conferencia.html) usa as dez peças reexportadas do DAT/SPR. Os pixels coincidem com a prévia aprovada. As seis combinações mantêm 41 pixels de contato entre as partes. As simulações cobriram 234 camas em 203 casas, com 468 usos do pacote e 936 verificações do ciclo de IDs.
- A versão 20261224-040254-610929 precede o alinhamento da cópia operacional com o mapa oficial, que permaneceu intacto. As versões 20261224-040826-648510 e 20261224-040933-925841 precedem a criação das duas cabeceiras e a substituição das quatro peças ocupadas existentes, respectivamente.
- PNGs e manifestos em `importados/cama-natalina-ocupada-20261224/`. Relatórios em `reports/*cama-natalina-ocupada-20261224.json`. Validação profunda aprovada, com as 50 lacunas preexistentes de IDs no OTB. Sincronização conferida no servidor, PC, mobile, Studio e RME, com envio confirmado do SPR e verificação da referência do RME.

## 24/12/2026 — Peseira da Cama Natalina vertical

- As peseiras vazia (SID 27991, CID 27106) e ocupada (SID 27993, CID 27108) subiram 4 pixels na tela de 64 × 64. A emenda fecha com 41 pixels de contato. O DAT preserva o layout, e o OTB conserva os IDs e as propriedades.
- A versão 20261224-031503-590528 precede a operação. Os PNGs e o manifesto estão em `importados/cama-natalina-peseira-20261224/`. Os relatórios estão em `reports/*cama-natalina-peseira-20261224.json`.
- A [prévia aprovada](export/cama-natalina-peseira-20261224/camas-ordem-do-client.html) segue a ordem de desenho do PC e do mobile. Na mesma diagonal, os SQMs são desenhados em ordem crescente de X. Isso corrige o recorte que aparecia na simulação anterior da casa 95 de Sunagakure. As duas peças mantêm a posição horizontal original.
- Validação profunda aprovada com os mesmos avisos da base. O mapa foi preservado. Sincronização com servidor, PC, mobile, RME e Studio concluída, com referência do SPR do RME verificada.

## 24/12/2026 — Cama Natalina horizontal

- O pacote 28101 agora serve em camas horizontais e verticais. A versão horizontal usa os SIDs 28112–28113 quando vazia e 28114–28115 quando ocupada, com CIDs 27159–27162. Os dois estados usam a mesma arte, conforme a versão vertical.
- `import-cloned-items` usou as referências 17832, 17833, 17881 e 17882, com versão 20261224-024719-477187. As artes 64 × 64 e o manifesto estão em `importados/cama-natalina-horizontal-20261224/`.
- Os testes de pixels, a validação profunda, a sincronização para servidor, PC, mobile, RME e Studio e a verificação da referência do SPR do RME passaram. Relatórios em `reports/*cama-natalina-horizontal-20261224.json`. O mapa e a cama vertical foram preservados.

## 24/12/2026 — Destaque de 19 materiais de loot

- Em `assets/items/items.xml`, receberam `very_rare` os itens 11469, 11515, 11517, 11519, 11521, 11523, 14487, 27510, 27512, 27782, 28108 e 28109. Receberam `rare` os itens 14507, 27504, 27506, 27509, 28033, 28039 e 28049.
- Alteração exclusiva de classificação visual, sem alteração em chance, equipamento, DAT, SPR, OTB ou mapa. Os materiais passam a ter destaque na mochila e confirmação de venda nos NPCs que os compram.
- Validação profunda sem erros, preservando o aviso anterior de 50 lacunas no OTB. Sincronização, compactados e referência SPR do RME conferidos. Relatórios em `reports/*drop-rarity-20261224-011259.json`.

## 24/12/2026 — Queimadura do vulcão

- A outfit 1592 usa as sprites 357971–358121 para sobrepor as chamas ao jogador. A folha de 256×704 reúne norte, leste, sul e oeste em células de 64×64. Direita e esquerda são idênticas nos arquivos recebidos. O DAT contém um grupo Idle de 11 quadros de 100 ms com `animateAlways` ativo e deslocamento (0, 0).
- A reexportação reproduziu os pixels e a transparência das quatro direções. OTB, XML, OTML e mapa foram preservados. Validação profunda sem erros e com o aviso anterior de 50 lacunas no OTB. Conferidos os 37 destinos, os arquivos compactados e a referência SPR do RME após o envio.
- Versão de recuperação `20261224-004059-596899`. PNGs e manifesto em `importados/queimadura-vulcao-20261224/`. Relatórios em `reports/*-queimadura-vulcao-20261224.json`.

## 23/12/2026 — Guizos de dezembro

- Adicionados Kakashi's Guizos ativo (SID 28110, CID 27157) e vencido (SID 28111, CID 27158). Os PNGs 32×32 e as propriedades foram preservados a partir dos itens 27501 e 27502. O prazo do novo Guizo vai de 25/12/2026 às 10h até 27/12/2026 às 23h59.
- Versão `20261223-233049-828500`. Conferidos os PNGs exportados, os vínculos individuais do OTB, o mapa oficial e as cópias do servidor, PC, mobile, RME e NWO-STUDIO. O SPR do RME foi enviado e conferido. Validação profunda sem erros, com as mesmas 50 lacunas de SID anteriores à inclusão.
- Manifesto e PNGs em `importados/guizos-dezembro-20261223/`. Relatórios em `reports/import-guizos-dezembro-20261223.json`, `reports/sync-guizos-dezembro-20261223.json` e `reports/validation-guizos-dezembro-final-20261223.json`.
- A integração com a main preserva os Presentes Natalinos empilháveis na mochila e os três vínculos de piso. A nova versão 20261223-234243-195412 reúne os ajustes nos seis SIDs e os dois Guizos. A comparação entre DAT e OTB não encontrou diferenças de empilhamento. Conferidos os 37 destinos da sincronização. Relatórios em `reports/properties-guizos-presentes-20261223.json`, `reports/validation-final-guizos-presentes-20261223.json` e `reports/sync-guizos-presentes-20261223.json`.

## 23/12/2026 — Ajustes de PvP e itens do mapa

- O mapa do servidor recebeu a marcação PvP em 4.490 posições dos andares 2 a 7 na região da dungeon do Boneco de Neve, entre x 873 e 933, y 2580 e 2632. As zonas de proteção e os vínculos das casas foram preservados.
- Houve ajustes de itens em outras 24 posições. No andar 6 foram retirados uma árvore, um presente e duas pilhas de presentes entre x 1255 e 1257, y 825 e 826. Os demais ajustes ficam nos andares 8 e 9, entre x 905 e 916, y 571 e 598. Os XMLs, inclusive o de spawns, permaneceram iguais aos da publicação anterior.
- O servidor, o NWO-ASSETS e o Studio compartilham o ZIP de SHA-256 `38B6DF235C14B4B416790A2AAB556C4E695CAA887C6293363F8AC45B1E89F6A7`. O ZIP e o RAR do Studio contêm apenas `mapanovo.otbm`, de SHA-256 `FB811FC61E02B0B013189BBB3A5CEBA265EA99F3225E6A7E7D4E0F9193BB1D83`.
- Versão de recuperação `20261223-134904-720000` testada e 37 destinos conferidos. Verificação do SPR no RME aprovada. Validação profunda sem erros, com o aviso anterior de 50 lacunas entre IDs no OTB. Relatórios em `reports/*-mapa-20261223-fb811f.json`.

## 22/12/2026 — O Caminho Silencioso e Iwagane Monk

- No andar 8 de O Caminho Silencioso, 1.304 posições entre x 2716 e 2780, y 811 e 842 deixaram de ser zona de proteção e mantiveram a marcação de PvP. Os pisos e itens foram preservados.
- Iwagakure recebeu 27 novos pontos de Iwagane Monk, com reaparecimento em 60 segundos. São 15 no andar 2, sete no andar 3 e cinco no andar 4. A auditoria confirmou que estão livres de bloqueios e duplicações. Nenhum ponto anterior foi removido.
- O servidor, o NWO-ASSETS e o Studio compartilham o ZIP de SHA-256 `AE77DF693121116AF69F0EA6B83C7CDCA6F4A888583692AFCA8939EC1F6CCAD0` e o XML de spawns de SHA-256 `9799107DA41C2AF0E65EA149AF6A580DCE940B97FA8CB99975F3D50B96E5F397`. O ZIP e o RAR do Studio contêm somente `mapanovo.otbm`, de SHA-256 `836CB030A4DFF4EE37BE0E7ECEDF14331BB0704A66D1ED2BA3B0C69A40164153`.
- Versão de recuperação `20261222-183951-969578` testada e 37 destinos conferidos. Verificação do SPR no RME aprovada. Validação profunda sem erros, com o aviso anterior de 50 lacunas entre IDs no OTB. Relatórios em `reports/*-mapa-spawns-20261222-836cb0.json`.

## 22/12/2026 — Armas de Kirigakure e Iwagakure

- Ajustados o ataque e a penetração da Mist Assassin Gloves (24300) para 1.250 e 850, da Chakra Mist Sword (24289) para 1.200 e 860 e da Iwa Gloves (24345) para 1.500 e 1.100. A Iwa Gloves passa a exigir nível 450 para equipar no servidor.
- A sincronização atualizou o XML no servidor, no RME e no Studio. Os visuais e as propriedades do DAT e do OTB foram preservados.

## 22/12/2026 — Troca visual do Ferrão da Rainha

- Mantidos o SID 28109, o CID 27156 e todas as propriedades do item. A aparência estática passou da sprite 357967 para a 357968. O PNG recebido de 28×19 foi colocado em 32×32 sem deslocar a silhueta. A reexportação confirmou a alteração de cor em 44 pixels e preservou os 165 pixels visíveis nas mesmas posições.
- Versão de recuperação `20261222-120933-497483`. Originais e manifesto em `importados/ferrao-replace-20261222/`. Relatórios em `reports/*-ferrao-replace-20261222.json`. Validação profunda sem erros, mantido o aviso anterior de 50 lacunas no OTB. Conferidos os 37 destinos, os arquivos compactados e a referência SPR do RME após o envio.

## 22/12/2026 — Ferrão da Rainha

- Novo ingrediente empilhável `Ferrão da Rainha` (SID 28109, CID 27156, sprite 357967) para a Lâmina da Colmeia. Clonado do Earth core (14487/13610), com as mesmas flags DAT e OTB do Sting (11582/10705). Market e saque rápido habilitados. Catálogo Lua atualizado por nome, SID e CID. Receitas e drops permanecem inalterados.
- O desenho estático recebido em `image.png` (25×21) foi centralizado em 32×32 com margem transparente. Os 165 pixels visíveis foram conferidos na reexportação. Fontes e manifesto em `importados/ferrao-da-rainha-20261222/`.
- Versão de recuperação `20261222-115851-616700`. Validação profunda sem erros, com o aviso anterior de 50 lacunas no OTB. Conferidos os 37 destinos, os arquivos compactados e a referência SPR do RME após o envio. Relatórios em `reports/*-item-image-20261222.json`.

## 22/12/2026 — Colmeia dos Kamizuru no andar 10

- O mapa oficial do servidor mudou em 12 posições entre x 559 e 563, y 250 e 254, z 10. As zonas de proteção e as 231 casas foram preservadas. Os tamanhos das casas conferem com os pisos sem bloqueio no RME. Todos os 10.634 IDs de itens encontrados no mapa existem no OTB.
- O servidor, o NWO-ASSETS e o Studio usam o mesmo ZIP de SHA-256 `FCFCF0616AB58C9841D20A6F57B30E8B907DBF544946C1B4B4ED175C6DE15075`. O ZIP e o RAR do Studio contêm apenas `mapanovo.otbm`, com SHA-256 `84CC04D6A6B89AE251CF7878DE0A7217F7EABB84E07313D5D8AB075D0823B5DC`.
- O NWO-ASSETS testou a versão `20261222-114942-884982`, validou a árvore do mapa e conferiu 37 destinos na sincronização. A verificação do SPR no RME passou. A validação profunda manteve o aviso anterior de 50 lacunas no OTB, sem erros. Os XMLs, o DAT, o SPR e o OTB foram preservados.
- Relatórios em `reports/` com o sufixo `-mapa-zip-20261222-84cc04.json` e os prefixos `adopt`, `audit-final`, `inspect-world`, `validation-final`, `sync-runtime`, `archives`.

## 22/12/2026 — Mapa do vulcão e decoração de Natal

- ZIP do servidor, NWO-ASSETS e Studio conferidos com o OTBM oficial de SHA-256 `A8A51BF688AA76D59E4A716CF6701410B203DE2205151D9A6AD621FD3D9800B2`. Cada ZIP contém somente `mapanovo.otbm`. O RAR do Studio contém o mesmo mapa. Os OTBMs já estavam alinhados e foram preservados.
- No servidor, a decoração vermelha mudou de (1255, 700, 6) para (1255, 707, 6). O som do vulcão e o brilho Map - Bloom compartilham a máscara `mask-10` nos andares 0 a 4.
- Árvore OTBM balanceada, validação profunda sem erros e aviso preexistente de 50 lacunas no OTB. Relatórios em `reports/*-mapa-zip-20261222-a8a51b.json`.

## 22/12/2026 — Correção do Coastal Vest

- O Coastal Vest passou do SID 24231 (CID 23346) para o SID 27055 (CID 26170, antigo 19-109 Cloth). Mantidos 150 de armadura, nível 60 e slot de corpo. O SID 24231 voltou ao estado anterior, sem cadastro no XML. Não houve conversão de inventários. O CID 24231 de Genjutsu continua associado ao SID 25116.
- Corrigidos os drops de Swordsman, Strong Swordsman, Elite Swordsman e Swordsman Boss, o catálogo, a coleta rápida, o equipamento e o projeto Coastal. Preservados os percentuais, a descoberta, o histórico de drops e a última peça do projeto.
- A aparência 32 × 32 já existia. DAT, SPR, OTB e mapa permaneceram intactos. Validação profunda sem erros, mantido o aviso de 50 lacunas no OTB. Sincronização verificada em 37 destinos, com alteração apenas do XML no servidor, RME e Studio. Verificação do SPR do RME aprovada. Relatórios em `reports/*-coastal-vest-27055-20261222.json` e PNGs em `export/coastal-vest-27055-20261222/`.

## 22/12/2026 — Veneno e explosão do Kankuro Natalino

- Somente a outfit equipada 437 usa o veneno violeta glacial 3529 no M2, M3 e M4 (base 3342) e a explosão gelo azul 3530 no E4 (base 225). Mantidos os projéteis, o dano e os efeitos das outras outfits. O veneno conserva os 9 quadros de 100 ms e a explosão mantém 15 quadros de 30, 80 e 100 ms e o deslocamento de 32 × 32.
- Versão `20261222-104036-187871`, sprites 357777–357966. Reexportação validada pixel a pixel, com transparência original. Arquivos em `importados/kankuro-gelo-20261222/` e relatórios em `reports/*-kankuro-gelo-20261222.json`. Validação profunda sem erros, mantido o aviso de 50 lacunas no OTB. Conferidos os 37 destinos, os RARs, o envio do SPR ao TESTESERVER e a referência do RME.
- Teste Lua de cores aprovado nas quatro outfits com e sem Sanshou. O teste geral das marionetes passou pelos lançamentos e parou na verificação preexistente do efeito 117 do E2, sem repetição e deslocamento no OTML original. Esse efeito foi preservado.

## 22/12/2026 — Núcleo Vulcânico

- Novo material empilhável `Núcleo Vulcânico` (SID 28108, CID 27155), com market e saque rápido como o Earth core (14487/13610). Preservado o Volcanic Core (27509/26624). Catálogo Lua atualizado por nome, SID e CID. Sem mudanças em consumo, receitas ou drops.
- Opção A carmim, 18 quadros de 32×32 a 100 ms, sprites 357759–357776. A reexportação reproduziu os pixels aprovados. PNG e manifesto em `importados/nucleo-vulcanico-20261222/`.
- Versão dos itens `20261222-103147-642287`. Validação profunda sem erros, mantido o aviso anterior de 50 lacunas no OTB. Conferidos os 37 destinos, arquivos compactados e referência SPR do RME. Relatórios em `reports/*-nucleo-vulcanico-20261222.json`.

## 22/12/2026 — Mapa de Natal e entrada da Snowman Dungeon

- Atualizados os três ZIPs e o RAR do Studio a partir do OTBM oficial do servidor. SHA-256 do mapa `2E0CB1A7C230EBE26735C2EF4AF5577C3382877F26571AFB0438FC33F3A31D6E` e do ZIP `BEAD5AF25AD1FA1429AD17F8A70458C81DC30A3976EF33F4236CE80666C97C75`. O XML do servidor acompanha a remoção de `natal-christmas-azul.png` em (1255, 706, 6).
- Comparação com a versão anterior encontrou 28 posições alteradas, sem mudança nas flags de proteção. O piso da Snowman Dungeon com action ID 45128 passou para (1256, 701, 6). Nove árvores de Natal receberam o action ID 45300. Os 9.043.414 pisos foram conferidos, com 231 casas compatíveis com o XML e sem itens ausentes do OTB.
- Versão de recuperação `20261222-093630-150583`. Relatórios em `reports/*-mapa-zip-20261222-2e0cb1.json`. Validação profunda sem erros, mantido o aviso anterior de 50 lacunas no OTB. Conferidos os 37 destinos, arquivos compactados e referência do RME.

## 22/12/2026 — Outfits Noel, tecidos de Iwagakure e pacotes natalinos

- 30 outfits Noel novas de 440 a 469, com 4 direções e 8 quadros em pé e 8 andando. Foram preservados os deslocamentos das bases, inclusive os de aura e posição do Zabuza. Cada personagem usa a storage indicada em `importados/noel-20261222/outfits-noel-20261222.csv`, de 89200 a 89229, com valor 1 para liberar. Exemplo de uso futuro no evento — Neji Noel 448, vocação 9, SKIN_NEJI_NOEL 89208. Sem entrega automática nem oferta na loja. As skins Natalino de 437 a 439 continuam separadas.
- Substituição visual dos tecidos 28033 a 28037, CIDs 27135 a 27139, com as propriedades anteriores. Pacotes da cama, banheira e dummy 28101, 28102 e 28103 passam a usar os CIDs exclusivos 27152, 27153 e 27154. O importador de itens clonados agora permite separar uma aparência compartilhada usando a coluna opcional `detach_from_client_id`. Mantidos os demais vínculos, inclusive 14597, 11122, 11118 e 28104. Catálogo Lua atualizado para os três pacotes.
- Versões `20261222-071530-854474`, `20261222-071654-863085` e `20261222-072054-972757`. Sprites 350071 a 357758. Relatórios em `reports/*-noel-20261222.json`. Conferidos os 38 PNGs por reexportação, os 37 destinos e os RARs. Referência do RME atualizada e conferida após envio ao TESTESERVER. Mapa e items.xml preservados. Validação profunda sem erro, com o aviso anterior de 50 lacunas no OTB.
- Passaram 57 testes dos importadores, 13 cenários simulados do evento e as verificações de persistência, premium e visuais de Neji e Lee. As invocações do Kankuro passaram com 437 e 469. O teste completo para na verificação do efeito 117 do E2, que já estava sem isLoop e sem o deslocamento esperado no effects.otml do PC e mobile. Esse arquivo permaneceu intacto.

## 22/12/2026 — Neve e gelo nas skins natalinas

- Kankuro 437 usa 3513–3515 nas invocações, dispersões e faísca do Karasu. Veneno e explosão mantêm a aparência anterior. Neji 438 usa 3516 no M2, 3517–3519 na rotação do E1, 3520–3523 no E2 e 3524 no E4. Os subIDs de cancelamento foram preservados. Rock Lee 439 usa 3525 no anel do M2, 3526 no M4, 3527 no E2 e no script inativo do M5, e 3528 no E4. O restante do lote anterior do Lee continua valendo.
- 16 efeitos acrescentados por referência no DAT, sprites 348634–350070. O importador aceita atlas por referência para preservar o formato dos quatro jatos do Neji usando 36 blocos em 192 × 192 por quadro. Mantidos tempos, transparência, deslocamentos, ordem e repetições. Reexportação conferida pixel a pixel com as cores da prévia. Originais, folhas importadas, manifesto e função de cor em `importados/natal-gelo-20261222/`.
- Versão `20261222-064629-506481`. Relatórios `reports/*-natal-gelo-20261222.json`. Validação profunda sem erros, com o aviso já existente sobre 50 lacunas no OTB. Conferidos 37 destinos e os arquivos RAR. SPR recebido pelo TESTESERVER e referência do RME verificada. Mapa, OTB e itens preservados.
- Testes de seleção por outfit, cancelamento e combate simulados com Lua 5.1. O teste geral de marionetes ainda encontra divergências anteriores na configuração do efeito 117 e no formato textual do registro do Kankuro Fragment, que continua com market = true.

## 22/12/2026 — Jutsus do Rock Lee Natalino

- O servidor seleciona a versão natalina somente com a outfit 439 equipada. M2 2330 → 3507, M3 2356 → 3508, M4 2576 → 3509, E2 2578 → 3510, E3 1063 → 3511 e E4 1453 → 3512. O E2 usa também o projétil 108 no lugar do 147, com seleção conjunta a cada ricochete. O script do M5 compartilha o 3510 e continua sem registro ativo.
- O importador de efeitos aceita `reference_effect_id` para herdar o registro visual do DAT ao acrescentar uma variante. Foram preservados os tempos individuais do E3, a luz do M3 e os deslocamentos e opacidades do OTML. As sete folhas reexportadas conferem com os pixels aprovados. Os originais, as adaptações e os dois manifestos ficam em `importados/lee-jutsus-20261222/`.
- Versões testadas `20261222-062522-143877` e `20261222-062648-229918`. Novos sprites 348243–348633. OTB, XML de itens e mapa preservados. A validação profunda manteve apenas o aviso preexistente de 50 lacunas de Server IDs. Sincronização verificada nos 37 destinos, incluindo desktop, mobile, Studio e RME, com teste dos RARs e conferência da referência SPR após envio ao TESTESERVER.
- Relatórios em `reports/*-lee-jutsus-20261222.json`. Testes dos importadores, simulação Lua 5.1 das cinco outfits com troca durante o E2 e teste de regressão do dash aprovados.

## 22/12/2026 - Skins de Natal de Kankuro, Neji e Rock Lee

- Importadas as outfits Kankuro Natalino (437), Neji Natalino (438) e Rock Lee Natalino (439), com referências 337, 309 e 308. Os três PNGs de 256×1024 e o manifesto estão em `importados/skins-natal-20261222/`. Os grupos Stand e Walk têm oito quadros de 100 ms nas quatro direções. A reexportação confirmou os pixels originais. Sprite IDs 347475 a 348242.
- Loja de KC, ofertas 42 a 44, por 50 KC cada até 31/12/2026 às 23h59 de Brasília, sem desconto adicional. Desbloqueios permanentes nas storages 89079 a 89081, vocações 36, 9 e 8. Testes com saldo simulado cobriram o prazo, o preço, a compra duplicada e a permanência das skins.
- A cópia operacional foi alinhada ao mapa oficial B85C245A… sem editar o servidor. Para preservar o evento, foram incorporados do servidor os SIDs 28100 a 28107 e a descrição do 27996. O ajuste da outfit 1555 dos clientes foi mantido. O único aviso da validação final corresponde ao intervalo livre 28050 a 28099 do OTB do servidor.
- Versões 20261222-055517-253796 (mapa), 20261222-060010-154078 (preservação) e 20261222-060122-100497 (outfits). Sincronização verificada nos 37 destinos e nos RARs. Referência do RME enviada e verificada. Relatórios em `reports/preservar-natal-20261222.json`, `reports/import-skins-natal-20261222.json`, `reports/verify-skins-natal-20261222.json`, `reports/validation-final-skins-natal-20261222.json` e `reports/sync-runtime-skins-natal-20261222.json`.

## 22/12/2026 — Coastal Set e equipamentos do card #247

- Coastal Hat 27056/26171, Vest 24231/23346, Legs 27054/26169, Shoes 27050/26165 e Ring 27061/26176 (SID/CID) receberam nomes e atributos em `assets/items/items.xml`. Dread Mask 27063/26178 e Shadow Hood 24270/23385 usam as aparências existentes. Os materiais 27511 e 11524 foram diferenciados pelo nome.
- Red Wanderer's Hat 27505/26620 e Iwa Vest 14526/13649 passaram a equipamentos individuais. A única propriedade alterada no DAT e no OTB foi a retirada de `stackable`. Preservados o Iwa Vest 24348, o SPR e o mapa. Versão `20261222-063247-871423` e manifesto em `importados/equipamentos-247-20261222/propriedades-equipamentos-247-20261222.csv`.
- Conferidos 13 PNGs antes e depois e os 37 destinos da sincronização, incluindo servidor, PC, mobile, RME e Studio. Arquivos compactados testados e referência do RME verificada. Relatórios em `reports/properties-gear-247-20261222.json`, `reports/sync-runtime-gear-247-20261222.json` e `reports/validation-final-gear-247-20261222.json`. As 50 lacunas de SIDs já existiam na validação inicial.

## 22/12/2026 — Golden Stinger da Bee Dungeon (#246)

- Atualizados somente os nomes e atributos de oito equipamentos em `assets/items/items.xml`. Pares SID/CID do elmo 28006/27121, colete 28002/27117, calças 28007/27122, botas 28003/27118, luvas 28004/27119, lâmina 27988/27103, amuleto 28001/27116 e anel 28008/27123. Capuz 28005/27120 reservado. As aparências de 15/12 foram reaproveitadas sem alterações em DAT, SPR, OTB ou mapa.
- No servidor de testes, cada peça tem chance independente de 1% por rodada da recompensa final. Nível 450 para equipar. Oito peças com 100% dos atributos somam 4.200 de Attack no +0 e 10.600 no +8.
- Validação profunda sem erros. Mantido o aviso anterior de 50 lacunas entre IDs do OTB. A sincronização atualizou o XML do servidor, do RME e do Studio, validou os pacotes e conferiu 37 destinos. Referência do RME aprovada. Relatórios em `reports/{plan,validation-before,validation-xml,sync-runtime,validation-final}-golden-stinger-246-20261222.json`.

## 22/12/2026 — Culinária com os nove peixes

- Peixe Grelhado (28041/27143), Sashimi de Fugu (28042/27144) e Unagi ao Molho (28043/27145) agora podem ser consumidos diretamente. Removidas as flags de uso com alvo no DAT e OTB. As imagens originais foram preservadas.
- Atualizados os requisitos e as descrições dos seis pratos. Sopa de Carpa virou Sopa de Peixe (14556) e Postas de Robalo virou Postas de Peixe (14558). O Ensopado de Peixe do Oásis (14557) exige nível 150 para consumo.
- Versão 20261222-061548-226943. Validação profunda e sincronização do lote aprovadas. Referência SPR do RME conferida. Relatórios em reports/properties-culinaria-20261222.json, reports/validation-final-culinaria-20261222.json e reports/sync-runtime-culinaria-20261222.json.

## 21/12/2026 — Mapa das 19h07 e minimapas de Iwagakure

- Os ZIPs de distribuição do servidor e do Studio foram atualizados pelo NWO-ASSETS. Os três ZIPs e o RAR do Studio contêm somente mapanovo.otbm e conferem com o mapa oficial de SHA-256 81ca26c2f42b268f5321e3b9cbb947ef7aca77dd142c1be36ef3b9b5875770f9. Nenhum OTBM ou XML foi editado.
- A comparação com o pacote anterior identificou 31 posições alteradas nos andares 4 a 6, com seis escadas duplas. As 24 saídas têm piso e estão livres de bloqueio sólido. Nenhum spawn está nas posições alteradas ou nas saídas.
- Validação profunda com zero erros e avisos, conferência do RME, das 28 regiões 3D do PC e dos minimapas 2D do PC e do mobile. Relatórios em reports/archives-mapa-minimap-20261221-2002.json, reports/tiles-mapa-minimap-20261221-2002.json, reports/stairs-mapa-minimap-20261221-2002.json, reports/minimaps-mapa-minimap-20261221-2002.json, reports/validation-final-mapa-minimap-20261221-2002.json e reports/minimap-publicacao-20261221-81ca26.json.

## 21/12/2026 - Balanceamento dos sets de Kirigakure e Iwagakure (card 245)

- Ajustados os atributos das 12 peças de Mist Assassin, Mist Survivor e Iwa Hybrid no items.xml. O catálogo de itens foi atualizado pelos IDs de servidor e de cliente e pelo nome. As luvas, os acessórios, o Iwa Curador e os arquivos DAT, SPR e OTB foram preservados.
- A cópia operacional e seu ZIP foram alinhados ao mapa do servidor, sem editar nenhum piso do original. Versão de segurança 20261221-191019-021221. Mapa oficial com SHA-256 81ca26c2f42b268f5321e3b9cbb947ef7aca77dd142c1be36ef3b9b5875770f9. Os ZIPs de distribuição do servidor e do Studio ficaram fora desta alteração.
- A sincronização conferiu 37 destinos, os pacotes RAR e a referência do RME. A conferência final passou sem erros ou avisos. Relatórios em reports/plan-sets245-20261221-1908.json, reports/sync-runtime-sets245-20261221-1908.json e reports/validation-complete-sets245-20261221-1908.json.

## 21/12/2026 - Deslocamento de cinco spawns de Iwagakure

- Cada monstro passou para um SQM vizinho livre no mesmo andar. Preservados o raio, a direção, o respawn de 60 segundos e o mapa oficial.
- Enraged Monk de (473, 301, 4) para (473, 300, 4).
- Ancient Shinobi de (977, 509, 4) para (977, 510, 4).
- Ancient Shinobi de (1022, 576, 6) para (1021, 577, 6).
- Dirt Pugilist de (669, 282, 7) para (670, 283, 7).
- Chakra Golem de (654, 504, 7) para (653, 505, 7).
- XML sincronizado no servidor, no NWO-ASSETS e no NWO-STUDIO. Conferência em reports/position-after-spawns-adjacentes-20261221-0452.json.

## 21/12/2026 - Spawns de Iwagakure e pacotes do mapa

- Corrigidas 10 ocorrências de Dirt Samurai para Dirt Swordsman no andar 4, preservando as posições e os tempos de respawn. XML conferido nos três destinos.
- Sincronizados o mapa oficial do servidor, os três mapanovo.zip e o mapanovo.rar do NWO-STUDIO. O conteúdo dos pacotes confere com o OTBM oficial. Versão de segurança 20261221-043019-744283.
- Preservadas na base as configurações do PC para as oito placas do Caminho dos Selos e os efeitos 3501 a 3506. DAT, SPR e OTB permaneceram intactos. A referência do RME passou na conferência.
- Relatórios em reports/spawns-hunts-nomes-20261221-0427.json, reports/sync-mapa-hunts-nomes-20261221-0427.json e reports/validation-final-hunts-nomes-20261221-0427.json.

## 17/12/2026 - Restauro da passagem dos Kamizuru

- Recuperados 285 SQMs de PZ no andar 9, o selo 27791 em (561, 256, 9) e os 1.444 SQMs originais da sala no andar 10. Chegada em (561, 256, 10) e corda em (560, 256, 10).
- Preservados os bytes do mapa fora das 1.729 posições previstas. Mapa oficial, ZIP do servidor e mapa do NWO-STUDIO conferidos. Versão anterior 20261217-014445-979803. Relatório em reports/resultado-restauro-kamizuru-20261217.json.

## 17/12/2026 - Pilar Grande da Colmeia

- Importado o Pilar Grande da Colmeia no SID 28019 / CID 27134, com duas peças sobrepostas em um quadro de 128 × 128. O item usa as propriedades do SID 27987, incluindo colisão e ordem de desenho.
- Conferidos pixels, dimensões DAT, SpriteHash, mapeamento OTB, nome XML e 37 destinos sincronizados. Versão 20261217-012147-251922. Fontes em importados/pilar-sobreposto-20261217.

## 16/12/2026 - Correções e decoração de Natal

- Redistribuídos os patterns 4×4 da vegetação 27894–27906. Os bancos 27907–27910 agora usam uma aparência nevada por peça em uma grade 1×1×1.
- Neutralizados os pixels verdes das bordas 27803–27810. Os pisca-piscas 27800 e 27801 receberam luz 1/206 da referência 6494 no DAT e no OTB e mantiveram os dois quadros a 600 ms.
- Adicionados oito itens de pegadas nos SIDs 28009–28016 (CIDs 27124–27131) como sobreposições caminháveis de 32×32 com ordem de desenho superior à neve. A árvore para interiores, SID 28017/CID 27132, mantém os quatro quadros de 420 ms e a luz da referência.
- O poste de Natal 27913 alterna com o estado noturno 28018/CID 27133. A fase noturna mantém a distribuição de neve por coordenada e tem quatro quadros a 150 ms.
- Reexportação conferida, validação profunda aprovada e 37 destinos sincronizados. A cópia operacional do mapa foi alinhada à origem oficial 0DBB82DEE7F7. Fontes em importados/correcoes-natal-20261216 e relatórios em reports/.
- Versões verificadas. Padrões 20261216-034724-336422, aparências 20261216-034813-224610, novos itens 20261216-034941-706916 e propriedades 20261216-035045-008216.

## 15/12/2026 - Placas de Pressão de Fogo sobre o piso

- Reclassificadas as placas SIDs 27914 a 27917 e CIDs 27029 a 27032 como sobreposições caminháveis e fixas, com a mesma ordem de desenho do tapete SID 1794. As placas deixam de definir o piso e a cor de minimapa do tile.
- Mantidos os quatro mapeamentos, os pixels, o SpriteHash e a animação dos estados de transição. A varredura não encontrou ocorrências no mapa oficial.
- Validação profunda aprovada, 37 cópias sincronizadas e backup em versions/20261215-074758-613712/.

## 15/12/2026 - Restante do lote Colmeia e Natal

- Importadas 18 artes de itens e dois estados ocupados da cama, nos SIDs 27989 a 28008 e CIDs 27104 a 27123. A cama usa a mesma arte nos dois estados e mantém o vínculo entre cabeceira e pé. A banheira usa oito quadros de 100 ms.
- Registrados a banheira no fluxo de sauna e o dummy no treino de house, incluindo o reconhecimento do dummy no Auxiliador desktop e mobile. As peças do Set Abelha receberam somente os slots de equipamento e as propriedades de inventário.
- Outfits 1555 (Boneco de Neve, seis quadros a 140 ms por grupo), 1590 (Mini Elfo Natalino, 100 ms) e 1591 (Papai Noel estático). As poses fornecidas foram preservadas.
- Reexportação conferida pixel a pixel, validação profunda aprovada e 37 cópias verificadas por hash. Fontes e manifestos em importados/restante-colmeia-natal-20261215/.

## 15/12/2026 - Pilar e lâmina da colmeia

- Pilar da Colmeia no SID 27987 / CID 27102 como objeto fixo com colisão, usando o SID 3766 como base. A mesma arte foi cadastrada na outfit estática 1554 com uma pose de 64 × 64 nas quatro direções.
- Lâmina da Colmeia no SID 27988 / CID 27103, com os atributos e requisitos de equipamento da Assassin Sword SID 24226. A arma ocupa a mão esquerda, exige nível 250 e tem 1000 de ataque e 700 de penetração.
- Pixels reexportados conferidos e 37 cópias sincronizadas e verificadas por SHA-256. O mapa oficial do servidor manteve a versão usada para a importação.
- Fontes e manifestos em `importados/pilar-colmeia-arma-20261215/`. Backups em `versions/20261215-053419-191260/` e `versions/20261215-053511-887723/`.

## 14/12/2026 - Variações da lava carmim

- Importados 40 itens nos SIDs 27947–27986 / CIDs 27062–27101, incluindo 11 pisos bloqueantes e 29 fissuras, transições e detalhes. O piso 27934 permanece como a variante carmim do SID 10144.
- As folhas preservam transparência, quadros, padrões, propriedades e ritmos das referências. Os SIDs 27983 e 27984 mantêm a animação de ida e volta.
- Reexportação conferida pixel a pixel, mapa oficial preservado e sincronização de 37 destinos aprovada. PNGs originais, folhas importadas e manifestos em `importados/lava-carmim-variacoes-20261214/`. Relatórios `import-variacoes-lava-carmim-20261214.json`, `verify-variacoes-lava-carmim-20261214.json` e `sync-runtime-variacoes-lava-carmim-20261214.json`.
- Backups em `versions/20261214-230514-923860/`, `versions/20261214-230616-819838/` e `versions/20261214-230709-446247/`.

## 14/12/2026 - Figurinha Rara amarela

- Substituída a aparência da Figurinha Rara (SID 27728 / CID 26843) por `Maço_de_cartas_Amarela.png`. A animação de 18 quadros de 32 × 32 segue o ciclo de 2.570 ms dos maços azul e vermelho.
- IDs, definição XML e propriedades de movimentação e coleta preservados. O bit de animação no OTB foi ativado. A reexportação confere com a folha fornecida e a validação profunda e a sincronização dos 37 destinos foram aprovadas.
- Fonte, versão anterior da sprite e manifesto em `importados/figurinha-rara-amarela-20261214/`. Backup em `versions/20261214-223456-508022/`. Relatórios `import-figurinha-rara-amarela-20261214.json`, `verify-figurinha-rara-amarela-20261214.json` e `sync-runtime-figurinha-rara-amarela-20261214.json`.

## 14/12/2026 - Padrão XY nas paredes de magma

- SIDs 27924 e 27925 / CIDs 27039 e 27040 passaram ao padrão `X=3`, `Y=3`, `Z=1`. As três aparências de 64 × 64 alternam na ordem ABC, BCA e CAB nas linhas consecutivas. O SPR e as propriedades dos itens foram preservados.
- A reexportação corresponde à prévia aprovada. Validação profunda e sincronização com verificação dos destinos aprovadas. Fontes e manifesto em `importados/paredes-magma-patterns-20261214/`, backup em `versions/20261214-203938-737385/` e relatórios `repair-patterns-paredes-magma-20261214.json`, `verify-patterns-paredes-magma-20261214.json` e `sync-runtime-patterns-paredes-magma-20261214.json`.

## 14/12/2026 - Lava carmim e bordas

- Piso baseado no SID 10144 cadastrado no SID 27934 / CID 27049. O recolor carmim aprovado tem 20 quadros de 32 × 32 a 150 ms e bloqueia passagem no cliente (`unpassable`) e no servidor (`block_solid`).
- As 12 bordas e quinas SIDs 10100–10111 foram clonadas para 27935–27946 / CIDs 27050–27061 na mesma ordem. Mantêm propriedades, transparência, padrões e 10 quadros a 150 ms.
- Pixels reexportados e mapa oficial conferidos. Validação profunda e sincronização de 37 destinos aprovadas. Fontes e manifestos em `importados/lava-carmim-20261214/`; relatórios `import-bordas-lava-carmim-20261214.json`, `import-piso-lava-carmim-20261214.json`, `verify-lava-carmim-20261214.json` e `sync-runtime-lava-carmim-20261214.json` em `reports/`.
- Backups dos ajustes finais em `versions/20261214-201617-271621/` e `versions/20261214-201719-678514/`.

## 14/12/2026 - Ritmo dos indicadores de missão

- Efeitos 3445, 3446 e 3447 com quatro quadros de 120 ms, mantendo os ciclos originais. Versão 20261214-152534-720220. Relatórios em `reports/*npc-120ms-20261214.json`.

## 14/12/2026 - Efeito +UP

- Adicionado o Effect ID 3497 com texto +UP. A folha de 96 × 1152 mantém 12 quadros de 96 × 96 a 75 ms, com a opacidade, o deslocamento e o loop do efeito 1243.
- Os pixels reexportados correspondem à folha aprovada. A validação profunda e a sincronização de 37 destinos passaram. O Effect ID 1243 foi preservado.
- PNGs e manifesto em `importados/efeito-up-20261214/`. Backup validado em `versions/20261214-022654-040335/`. Relatórios `import-efeito-up-20261214.json`, `validation-efeito-up-20261214.json` e `sync-runtime-efeito-up-20261214.json` em `reports/`.

## 12/12/2026 - Fragmentos de Naruto, Sasuke, Sakura, Shikamaru e Choji

- Cadastrados os cinco fragmentos empilháveis de inventário nos SIDs 27929 a 27933 e CIDs 27044 a 27048. Os PNGs estáticos de 32 x 32 px usam as propriedades DAT e OTB do Kabuto Fragment (17241/16356).
- Os pixels reexportados correspondem aos originais e o mapa canônico manteve seu hash. A validação profunda e a sincronização de 37 destinos foram aprovadas.
- PNGs e manifesto em `importados/fragmentos-iniciais-20261212/`. Versão anterior `20261212-055407-387763`. Relatórios em `reports/import-fragmentos-iniciais-20261212.json`, `reports/verify-fragmentos-iniciais-20261212.json` e `reports/sync-runtime-fragmentos-iniciais-20261212.json`.

## 12/12/2026 - Lote restante de itens, efeitos e projétil

- Adicionados os SIDs 27914 a 27928 e CIDs 27029 a 27043. O Token Natalino 27922 usa a Kurama Silver Coin como base. A Mochila Natalina 27923 usa a mochila 1988 e tem 30 espaços. O Totem com Fogo 27921 usa o SID 1486 e mantém sua luz, elevação e animação de 75 ms por quadro.
- Substituída a arte da Tinta 11525. Adicionados os efeitos de areia 3493 a 3496 e o projétil 111. Ferrão 207, efeito do boss 3467 e tubarão 1481 identificados como duplicatas.
- Os originais, manifestos e arquivos preparados foram arquivados em importados/restantes-20261212/. A validação profunda e a sincronização dos assets foram concluídas com o mapa canônico preservado.
- Versões de backup: 20261212-040111-672707, 20261212-040208-412009, 20261212-040306-590766, 20261212-040359-558324.

## 12/12/2026 - Forge Essences e figurinhas animadas

- Substituídas as oito Forge Essences e as figurinhas Comum (27726), Incomum (27727) e Muito Rara (27729). A Figurinha Rara (27728) manteve a arte laranja. Foram preservados os IDs e as regras dos itens.
- Importados 692 sprites para 1.324 passos com os tempos de Sequencias.csv. Quadros repetidos reutilizam o mesmo Sprite ID. Validação de pixels, durações e cópias concluída.
- Versão anterior em versions/20261212-032428-175793/. PNGs e manifesto em importados/animados-20261212/. Relatórios import-animados-20261212.json, verify-animados-20261212.json e sync-runtime-animados-20261212.json em reports/.

## 12/12/2026 - Assets de Natal da viper-sistemas

- Foram adicionados 118 itens com SIDs 27796 a 27913 e CIDs 26911 a 27028. A árvore, o boneco de neve e a pilha de presentes ficaram em 27891, 27892 e 27893.
- Os 1.856 sprites foram anexados depois do último Sprite ID da main. As aparências antigas, as propriedades, os quadros e os pixels foram conferidos.
- Origem e manifesto em importados/natal-viper-20261212/. Auditoria em reports/import-natal-viper-main-20261212.json, reports/verify-natal-viper-main-20261212.json e reports/sync-runtime-natal-viper-main-20261212.json.

## 11/12/2026 - Textos do Scrap Cloth e das Forge Essences

- Corrigidos os plurais e as descrições do Scrap Cloth e das oito Forge Essences no XML canônico e no catálogo gerado do servidor.
- A validação profunda passou sem erros ou avisos. A sincronização verificou 37 destinos, com atualização do XML no servidor, RME e NWO-STUDIO. A versão anterior é 20261211-075244-421927.
- Relatórios em reports/desintegracao-textos-20261211.json, reports/validation-final-desintegracao-textos-20261211.json e reports/sync-runtime-desintegracao-textos-20261211.json.

## 11/12/2026 - Scrap Cloth e Forge Essences

- Substituída a aparência do Scrap Cloth no SID 26981 / CID 26096, em 32 × 32 estático. As oito Forge Essences receberam folhas verticais de 32 × 192 com seis quadros de 32 × 32 a 100 ms. Os IDs, propriedades e modos de animação foram preservados.
- Originais, folhas importadas e manifesto em importados/desintegracao-20261211/. Backup imutável em versions/20261211-074410-002418/. As nove aparências reexportadas coincidem pixel a pixel com as folhas aprovadas.
- A cópia operacional do mapa foi alinhada ao OTBM oficial preservando o arquivo do servidor. A validação profunda passou sem erros ou avisos. A sincronização conferiu 37 destinos por SHA-256 e testou três RARs.
- Relatórios em reports/import-desintegracao-20261211.json, reports/verify-pixels-desintegracao-20261211.json, reports/validation-final-desintegracao-20261211.json e reports/sync-runtime-desintegracao-20261211.json.

## 10/12/2026 - Referências Completas de Emiko

- Importada a sprite estática pintura completa.png, 32 × 32, nos SIDs 27793–27795 e CIDs 26908–26910. Foram clonadas as propriedades de 26959–26961, renomeados para Referência Incompleta I, II e III.
- Fonte original, arquivos usados na importação e manifesto em importados/emiko-referencias-20261210/. Versão imutável anterior em versions/20261210-024212-378176/.
- Pixels e SpriteHash conferidos. Validação final e sincronização de 37 destinos aprovadas. Relatórios em reports/import-emiko-referencias-20261210.json, reports/validation-emiko-referencias-20261210.json e reports/sync-runtime-emiko-referencias-20261210.json.

## 10/12/2026 - Saída alternativa de O Caminho Silencioso

- Rope Spot SID 384 adicionado ao SQM (2725, 840, 8) no mapa oficial. A pilha original e a flag da área foram mantidas.
- Versão anterior imutável 20261210-022051-015642. Mapa sincronizado com o servidor e o NWO-STUDIO. O mapanovo.zip do servidor contém somente o OTBM atualizado, com SHA-256 d22b97212b06cfa6a941d384f297cef16edf6bbf02f37bc5db27922745e37b99.
- Relatórios em reports/position-before-silent-rope-20261210.json, reports/position-after-silent-rope-20261210.json e reports/sync-runtime-silent-rope-20261210.json.

## 08/12/2026 - Lote de efeitos da pasta sprites

- Importados 45 efeitos nos IDs 3448 a 3492, com 100 ms por quadro. A folha de dash foi separada em quatro direcoes. As folhas da Bala de Ar tiveram somente margens transparentes ajustadas, com compensacao de ancoragem.
- O Tubarao corresponde ao efeito 1481 ja existente.
- Originais, folhas preparadas e manifesto em `importados/efeitos-20261208/`. Versao imutavel `versions/20261208-173820-092362/`.
- Relatorios `npc-effect-batch-inventory-20261208.json`, `import-effects-batch-20261208.json`, `validation-effects-batch-20261208.json` e `sync-runtime-effects-batch-20261208.json`.


## 08/12/2026 - Indicadores de missao nos NPCs

- Novos Effect IDs 3445 (exclamacao), 3446 (interrogacao cinza) e 3447 (interrogacao dourada).
- Cada efeito tem quatro frames de 96x96, com 100 ms por frame. A exclamacao e o cinza repetem, e o dourado tem um ciclo.
- Fontes e manifesto em `importados/npc-quest-effects-20261208/`. Backup validado em `versions/20261208-171117-082067/`.
- Relatorios `import-npc-quest-effects-20261208.json`, `validation-npc-quest-effects-20261208.json` e `sync-runtime-npc-quest-effects-20261208.json`.


## 07/12/2026 - Pergaminhos de Kiri e efeitos das Pills

- Pergaminho de Retorno a Kiri: SID 14618 / CID 13739 e SID 26953 / CID 26068, com nome e descricao de uso atualizados.
- Chakra Guard Pill: SID 11480 / CID 10596, com a reducao de 25% no custo de chakra das habilidades descrita no XML.
- Vitality Pill: SID 11479 / CID 10595, com as propriedades de item empilhavel e de uso direto verificadas no DAT/OTB.
- Os efeitos 891, 892, 894 e 897 foram configurados para repetir enquanto anexados. Cada ciclo tem oito frames de 100 ms.
- Preservados os cadastros de Nin-Amulet, Isha-Amulet e Goju-Amulet ja publicados no XML do servidor (SIDs 11484 a 11486).
- Relatorios: validation-development-corrections-20261207.json e sync-runtime-development-corrections-20261207.json.

## 03/12/2026 - Recast cancelavel do E1 do Neji

- Confirmado que os Effect IDs 2010 e 2013 nao eram usados por spells, helpers ou configuracoes de efeitos do servidor e dos clients; ocorrencias numericas em itens, storages, outfits e sons pertencem a namespaces distintos.
- O efeito longo 2009 foi dividido em inicio (2009, 4 frames), loop (2010, 3 frames) e encerramento (2013, 3 frames), todos com 100 ms por frame e `effect-displacement: 84 83`; o efeito 2010 foi configurado com `isLoop`.
- O E1 do Neji pode ser recastado depois de 1 segundo para cancelar o visual, self-snare, imunidade, reflect e pulsos pendentes. O encerramento natural continua ocorrendo em 5 segundos.
- Backup imutavel: `versions/20261203-050654-163055/`. Fontes, manifesto e efeito 2009 original de 51 frames: `importados/neji-e1-effects-20261203/`.
- Relatorios: `reports/import-neji-e1-effects-dry-run.json`, `reports/import-neji-e1-effects.json`, `reports/export-neji-e1-effects-after.json`, `reports/validation-neji-e1-effects-final.json` e `reports/sync-runtime-neji-e1-effects.json`.

## 01/12/2026 - Descricao da Vitality Pill

- A descricao do SID 11479 / CID 10595 informa +15 de Medicine em combate por 60 segundos e a reducao da penalidade de cura por sangramento de 50% para 40%.
- A alteracao de XML foi validada e sincronizada. Versao 20261201-100425-653074, relatorios validation-vitality-description-20261201.json e sync-runtime-vitality-description-20261201.json.

## 17/11/2026 - Triangulos Hive de mel

- Criados oito itens novos nos SIDs 27586-27593 / CIDs 26701-26708, pareados individualmente com os Server IDs 19908-19911 e 20303-20306.
- Todos preservam layout estatico 64x64. Os clones das referencias 19908-19911 e 20303-20304 mantem `ground_border` e `unmoveable`; os clones de 20305-20306 mantem somente `unmoveable`, conforme as configuracoes originais.
- Foram acrescentados oito sprites no intervalo 327403-327410. As reexportacoes coincidiram pixel a pixel com as fontes e propriedades DAT/OTB e layouts coincidiram integralmente com cada referencia.
- Backup imutavel: `versions/20261117-220815-623906/`. Fontes, manifesto e reexportacoes: `importados/hive-triangulos-20261117/`. Relatorios: `reports/import-hive-triangulos-dry-run-20261117.json`, `reports/import-hive-triangulos-20261117.json` e `reports/export-hive-triangulos-20261117.json`.

## 17/11/2026 - Diagonais de mel com e sem degrade

- Criados 32 carpets novos clonando individualmente os Server IDs 27320-27335. O conjunto com degrade ocupa SIDs 27554-27569 / CIDs 26669-26684; o conjunto sem degrade ocupa SIDs 27570-27585 / CIDs 26685-26700.
- As referencias 27322-27325 e 27334 permanecem como `pattern_x=2` em cada conjunto; as demais preservam seus layouts estaticos 32x32. Todas as propriedades DAT/OTB e as 32 definicoes XML `Carpet` foram clonadas das respectivas referencias.
- Foram acrescentados 42 sprites no intervalo 327361-327402. As 32 reexportacoes coincidiram pixel a pixel com os PNGs importados.
- Backup imutavel: `versions/20261117-220545-651191/`. Fontes, manifesto e reexportacoes: `importados/diagonal-mel-degrade-20261117/`. Relatorios: `reports/import-diagonal-mel-dry-run-20261117.json`, `reports/import-diagonal-mel-20261117.json` e `reports/export-diagonal-mel-20261117.json`.
- Os dois lotes foram validados e sincronizados em conjunto com servidor, clients desktop/mobile, RME-NARUTO e NWO-STUDIO. Relatorios: `reports/validation-diagonal-mel-triangulos-before-sync-20261117.json` e `reports/sync-runtime-diagonal-mel-triangulos-20261117.json`.

## 17/11/2026 - Itens Hive com mel

- Criados 29 itens novos nos SIDs 27525-27553 / CIDs 26640-26668 a partir da pasta `hive_itens_mel`.
- Os SIDs 27525-27537 clonam individualmente as configuracoes dos Server IDs 13273-13285, preservando `ground_border`, `unmoveable` e, onde existente, `ignore_look`.
- Os SIDs 27538-27553 clonam individualmente os carpets Server IDs 27320-27335. Os alvos correspondentes as referencias 27322-27325 e 27334 mantem `pattern_x=2`; as outras 11 pecas mantem layout estatico 32x32. As 16 definicoes XML `Carpet` foram clonadas para os novos Server IDs.
- Foram acrescentados 34 sprites no intervalo 327327-327360. As 29 reexportacoes coincidiram pixel a pixel com as fontes e todos os layouts e propriedades DAT/OTB coincidiram com suas referencias.
- Backup imutavel: `versions/20261117-195030-925254/`. Fontes, manifesto e reexportacoes: `importados/hive-itens-mel-20261117/`. Relatorios: `reports/import-hive-itens-mel-dry-run-20261117.json`, `reports/import-hive-itens-mel-20261117.json`, `reports/export-hive-itens-mel-20261117.json`, `reports/validation-hive-itens-mel-before-sync-20261117.json` e `reports/sync-runtime-hive-itens-mel-20261117.json`.

## 17/11/2026 - Diagonais de parede Hive normais e com mel

- Criados 12 itens novos estaticos 64x64 nos SIDs 27513-27524 / CIDs 26628-26639. Os SIDs 27513-27518 correspondem a `hive_diagonais_parede` e os SIDs 27519-27524 a `hive_diagonais_parede_mel`.
- Cada conjunto foi pareado em ordem com as referencias Server IDs 19902-19907 / Client IDs 19017-19022. As propriedades DAT/OTB e o layout 2x2 foram clonados individualmente: as referencias 19902, 19903, 19904 e 19906 permanecem paredes bloqueadoras; 19905 e 19907 preservam suas configuracoes nao bloqueadoras.
- Foram acrescentados 28 sprites no intervalo 327299-327326. As 12 reexportacoes coincidiram pixel a pixel com os PNGs importados e as propriedades DAT/OTB coincidiram com suas respectivas referencias.
- Backup imutavel: `versions/20261117-193053-462737/`. Fontes, manifesto e reexportacoes: `importados/hive-diagonais-20261117/`. Relatorios: `reports/import-hive-diagonais-dry-run-20261117.json`, `reports/import-hive-diagonais-20261117.json`, `reports/export-hive-diagonais-20261117.json`, `reports/validation-hive-diagonais-before-sync-20261117.json` e `reports/sync-runtime-hive-diagonais-20261117.json`.

## 16/11/2026 - Remocao da iluminacao dos carpets 27290-27299

- Removida exclusivamente a propriedade DAT `has_light` dos carpets SIDs 27290-27299 / CIDs 26405-26414, eliminando a luz de intensidade 2 e cor 144 sem alterar sprites, layouts, patterns ou propriedades OTB.
- Operacao versionada em `versions/20261116-230924-865647/`, com validacao profunda aprovada e zero erros. Relatorios: `reports/properties-remove-carpet-lights-27290-27299-20261116.json` e `reports/validation-remove-carpet-lights-27290-27299-final-20261116.json`.
- Assets sincronizados e verificados por hash no servidor, clients desktop/mobile, NWO-STUDIO e nos cinco destinos oficiais do RME-NARUTO. O sincronizador foi corrigido para deixar de publicar no RME 5.0 e passou nos quatro testes de publicacao e rollback. Relatorio: `reports/sync-runtime-remove-carpet-lights-rme-naruto-20261116.json`.

## 05/11/2026 - Correcao do displacement do E4 do Tobirama

- Corrigidos os efeitos 1477, 1478, 1479 e 1480 para `effect-displacement: 128 128`. O comando `/z <efeito>, 4, 4` desloca quatro SQMs em cada eixo; como cada SQM possui 32 pixels, o valor equivalente no OTML e 128 pixels por eixo.

## 05/11/2026 - Segundo remake do efeito 79 do Tobirama

- Substituida novamente a aparencia do Effect ID 79 pela folha `tobirama_skill-Sheet.png`, mantendo o layout de 13 frames de 192x224, 100 ms por frame, animacao sincrona e `effect-displacement: 64 64`.
- A importacao acrescentou 241 sprites no intervalo 302353-302593 e foi versionada em `20261105-172520-552145`. A reexportacao preservou todos os pixels visiveis; somente o RGB residual de 336 pixels totalmente transparentes foi normalizado.
- DAT/SPR e arquivos compactados foram validados e sincronizados com desktop, mobile e NWO-STUDIO. Fontes e manifesto: `importados/effect79-tobirama-skill-20261105/`. Relatorios: `reports/import-effect79-tobirama-skill-20261105.json`, `reports/export-effect79-tobirama-skill-20261105.json`, `reports/validation-effect79-tobirama-skill-20261105.json` e `reports/sync-runtime-effect79-tobirama-skill-20261105.json`.

## 05/11/2026 - Ajuste dos efeitos do E4 do Tobirama

- Configurado `effect-displacement: 4 4` nos Effect IDs 1477, 1478, 1479 e 1480 usados nas etapas de inicio, loop, cortes e encerramento da bolha.
- Metadados validados e sincronizados com os clients desktop/mobile e com o NWO-STUDIO. Relatorios: `reports/validation-tobirama-e4-rework-20261105.json` e `reports/sync-runtime-tobirama-e4-rework-20261105.json`.

## 05/11/2026 - Remake do efeito 79 do Tobirama

- Substituida a aparencia do Effect ID 79, usado no E4 do Tobirama, pelo remake `79.png`. Mantidos o layout de 13 frames de 192x224, a duracao sincrona de 100 ms por frame e as propriedades existentes; somente os pixels foram alterados.
- Importacao versionada em `20261105-164335-065216`, com 204 sprites acrescentados no intervalo 302149-302352. Registros DAT nao alvo, sprites anteriores, OTB, XML e mapa foram preservados.
- Validacao profunda, reexportacao e sincronizacao para desktop, mobile e NWO-STUDIO aprovadas. Fontes e manifesto arquivados em `importados/tobirama-effect79-remake-20261105/`; relatorios em `reports/import-effect79-remake-20261105.json`, `reports/export-effect79-remake-20261105.json`, `reports/validation-effect79-remake-20261105.json` e `reports/sync-runtime-effect79-remake-20261105.json`.

- 2026-10-23: Criados 107 itens novos para paredes e telhados de Iwagakure nos SIDs 26827-26933 / CIDs 25942-26048. O lote foi organizado em blocos: base 26827-26840, `01_arenito_dourado` 26841-26854, `02_areia_palha` 26855-26868, `03_ocre_queimado` 26869-26882, `04_terracota` 26883-26896, `05_oliva_seco` 26897-26910, `06_cinza_quente` 26911-26924 e telhados/variacoes 26925-26933. As 49 paredes clonam integralmente o SID 25565 / CID 24680 e mantem bloqueio de posicao/projeteis; as 51 pecas de telhado/piso usam as referencias 11864-11876, com os arquivos numerados 4-16 pareados sequencialmente e `piso1/piso2` baseados no 11864, preservando individualmente a diferenca entre telhados transitaveis e bloqueadores. As sete variantes `20.png` clonam o SID 25199 / CID 24314 como bordas nao moviveis. As 14 folhas de parede 192x64 foram importadas como tres patterns 64x64. Foram acrescentados 505 sprites (292677-293181). As 107 reexportacoes coincidiram byte a byte em RGBA com as fontes, layouts e propriedades DAT/OTB coincidiram com cada referencia, o mapa permaneceu inalterado e servidor, RME, clients desktop/mobile e NWO-STUDIO foram sincronizados. Backup imutavel: `versions/20261023-201848-046695/`. Fontes, manifesto e reexportacoes: `importados/iwa-city-walls-roofs-20261023/`. Relatorios principais: `reports/prepare-iwa-city-walls-roofs-20261023.json`, `reports/import-iwa-city-walls-roofs-dry-run-20261023.json`, `reports/import-iwa-city-walls-roofs-20261023.json`, `reports/pixel-properties-qa-iwa-city-walls-roofs-20261023.json`, `reports/sync-runtime-iwa-city-walls-roofs-20261023.json` e `reports/validation-final-iwa-city-walls-roofs-20261023.json`.

- 2026-10-23: Criados 13 itens novos nos SIDs 26814-26826 / CIDs 25929-25941, todos clonando integralmente DAT/OTB/XML do `Sand Gravel` SID 25599 / CID 24714. O SID 26814 e uma duplicacao visual e funcional exata do 25599, preservando as quatro variacoes 32x32 em `pattern_x=2` e `pattern_y=2`. Os SIDs 26815-26826 receberam, em ordem, os PNGs exportados das referencias 17350-17361, mantendo seus layouts proprios: quatro pecas 64x32 ou 32x64 e oito pecas 32x32. Todos preservam `ground_border`, `unmoveable`, grupo OTB 0 e `always_on_top`. Foram acrescentados 20 sprites (292657-292676). As 13 reexportacoes coincidiram byte a byte em RGBA com as fontes, as propriedades DAT/OTB coincidiram exatamente com o 25599, o mapa permaneceu inalterado e servidor, RME, clients desktop/mobile e NWO-STUDIO foram sincronizados. Backup imutavel: `versions/20261023-195820-425340/`. Fontes, manifesto e reexportacoes: `importados/sand-gravel-clones-20261023/`. Relatorios principais: `reports/import-sand-gravel-clones-dry-run-20261023.json`, `reports/import-sand-gravel-clones-20261023.json`, `reports/pixel-properties-qa-sand-gravel-clones-20261023.json`, `reports/sync-runtime-sand-gravel-clones-20261023.json` e `reports/validation-final-sand-gravel-clones-20261023.json`.

- 2026-10-23: Criados 16 itens novos do portao de Iwagakure nos SIDs 26798-26813 / CIDs 25913-25928, em ordem natural dos arquivos `parede1`, `pilar1-5`, `portao1`, `portao3-10` e `portao21`. Todos clonam integralmente DAT/OTB/XML do SID 25565 / CID 24680 (`Stone wall`), incluindo `unpassable`, `unmoveable`, `block_missile`, `block_solid` e `block_projectile`, portanto bloqueiam a posicao como paredes. Os cinco pilares usam aparencias estaticas 96x96; as outras onze pecas usam 64x64. Foram acrescentados 64 sprites (292593-292656). As 16 reexportacoes coincidiram byte a byte em RGBA com os PNGs recebidos, propriedades e flags coincidiram exatamente com a referencia, o mapa permaneceu inalterado e servidor, RME, clients desktop/mobile e NWO-STUDIO foram sincronizados. Backup imutavel: `versions/20261023-192317-218929/`. Fontes, manifesto e reexportacoes: `importados/portao-wall-items-20261023/`. Relatorios principais: `reports/import-portao-wall-items-dry-run-20261023.json`, `reports/import-portao-wall-items-20261023.json`, `reports/pixel-properties-qa-portao-wall-items-20261023.json`, `reports/sync-runtime-portao-wall-items-20261023.json` e `reports/validation-final-portao-wall-items-20261023.json`.

- 2026-10-23: Substituidas as aparencias dos itens SID 25562 / CID 24677, SID 25563 / CID 24678 e SID 25575 / CID 24690 pelas novas paredes de Iwagakure. Os SIDs 25562 e 25563 agora possuem tres patterns horizontais de 64x64 (`width=2`, `height=2`, `pattern_x=3`); o SID 25575 passou a uma aparencia unica de 64x64. Foi criado tambem o item novo SID 26797 / CID 25912, clonando integralmente DAT/OTB/XML do SID 25564 / CID 24679 e usando `image1.png` como aparencia estatica 32x32. Foram acrescentados 29 sprites (292564-292592); o reparo dos patterns reutilizou os sprites importados e manteve o SPR inalterado nessa etapa. As quatro reexportacoes coincidiram byte a byte em RGBA com os PNGs recebidos, o mapa permaneceu inalterado e servidor, RME, clients desktop/mobile e NWO-STUDIO foram sincronizados. Backups imutaveis: `versions/20261023-185346-544857/`, `versions/20261023-185455-265181/` e `versions/20261023-185614-882465/`. Fontes, manifestos e reexportacoes: `importados/iwagakure-remakes-20261023/`. Relatorios principais: `reports/import-iwagakure-remakes-20261023.json`, `reports/repair-iwagakure-remake-patterns-20261023.json`, `reports/import-iwagakure-image1-clone-20261023.json`, `reports/pixel-qa-iwagakure-remakes-20261023.json`, `reports/sync-runtime-iwagakure-remakes-20261023.json` e `reports/validation-final-iwagakure-remakes-20261023.json`.

- 2026-10-23: Criados 924 itens novos nos SIDs 25873-26796 / CIDs 24988-25911 em seis colecoes de recolors das 154 montanhas corrigidas SIDs 25408-25561 / CIDs 24523-24676. Os blocos contiguos sao: `01_arenito_dourado` 25873-26026, `02_areia_palha` 26027-26180, `03_ocre_queimado` 26181-26334, `04_terracota` 26335-26488, `05_oliva_seco` 26489-26642 e `06_cinza_quente` 26643-26796. Embora os PNGs estejam nomeados pelos IDs das referencias antigas, as propriedades foram clonadas dos itens recentes ja corrigidos, preservando exatamente DAT, OTB, XML, dimensoes, layers, patterns e animacoes; somente as sprites foram substituidas. As 924 folhas recebidas foram normalizadas deterministicamente do layout flattened-Z do Object Builder para o layout canonico, com 30 grupos de patterns reordenados conforme as referencias corrigidas, sem redimensionamento, suavizacao ou geracao por IA. Foram acrescentados 13.548 sprites (279016-292563). As 924 reexportacoes coincidiram pixel a pixel com as fontes normalizadas, o mapa permaneceu inalterado e servidor, RME, clients desktop/mobile e NWO-STUDIO foram sincronizados. Backup imutavel: `versions/20261023-184127-866991/`. Fontes originais, PNGs normalizados e manifesto: `importados/montanhas-recolors-clientid-20261023/`. Relatorios principais: `reports/prepare-montanhas-recolors-clientid-20261023.json`, `reports/import-montanhas-recolors-clientid-dry-run-20261023.json`, `reports/import-montanhas-recolors-clientid-20261023.json`, `reports/pixel-qa-montanhas-recolors-clientid-20261023.json`, `reports/sync-runtime-montanhas-recolors-clientid-20261023.json` e `reports/validation-final-montanhas-recolors-clientid-20261023.json`.

- 2026-10-23: Criados os itens animados Vulcao G no SID 25871 / CID 24986 e Vulcao M no SID 25872 / CID 24987, ambos clonados integralmente do Vulcao P SID 25569 / CID 24684. O Vulcao G usa 10 frames de 96x96 e o Vulcao M usa 10 frames de 64x64; ambos preservam a animacao sincrona de 100 ms por frame e todas as propriedades DAT/OTB/XML da referencia. Foram acrescentados 130 sprites (278886-279015). As duas reexportacoes coincidiram pixel a pixel com as fontes, o mapa permaneceu inalterado e servidor, RME, clients desktop/mobile e NWO-STUDIO foram sincronizados. Backup imutavel: `versions/20261023-183214-026427/`. Fontes e manifesto: `importados/vulcao-g-m-20261023/`. Relatorios principais: `reports/import-vulcao-g-m-dry-run-20261023.json`, `reports/import-vulcao-g-m-20261023.json`, `reports/pixel-qa-vulcao-g-m-20261023.json`, `reports/sync-runtime-vulcao-g-m-20261023.json` e `reports/validation-final-vulcao-g-m-20261023.json`.

- 2026-10-23: Criados 126 itens novos nos SIDs 25745-25870 / CIDs 24860-24985 a partir de sete colecoes recoloridas das 18 referencias SIDs 25575-25590, 25598 e 25600. Os blocos contiguos sao: `00_base_padronizada` 25745-25762, `01_arenito_dourado` 25763-25780, `02_areia_palha` 25781-25798, `03_ocre_queimado` 25799-25816, `04_terracota` 25817-25834, `05_oliva_seco` 25835-25852 e `06_cinza_quente` 25853-25870. Cada item preserva exatamente nome XML, propriedades DAT, grupo e flags OTB, dimensoes, layers e patterns da referencia correspondente, inclusive os layouts 4x3, 4x4, 4x1 e 2x1; somente a folha visual foi substituida. Foram acrescentados 588 sprites (278298-278885). As 126 reexportacoes coincidiram pixel a pixel com as fontes, o mapa permaneceu inalterado e servidor, RME, clients desktop/mobile e NWO-STUDIO foram sincronizados. Backup imutavel: `versions/20261023-182556-369408/`. Fontes e manifesto: `importados/paredes-recolors-20261023/`. Relatorios principais: `reports/import-paredes-recolors-dry-run-20261023.json`, `reports/import-paredes-recolors-20261023.json`, `reports/pixel-qa-paredes-recolors-20261023.json`, `reports/sync-runtime-paredes-recolors-20261023.json` e `reports/validation-final-paredes-recolors-20261023.json`.

- 2026-10-23: Criados 80 itens novos nos SIDs 25665-25744 / CIDs 24780-24859 a partir dos recolors das referencias SIDs 10058-10077. As quatro colecoes foram mantidas em blocos contiguos: `01_brasas_discretas` em 25665-25684, `02_frestas_laranja` em 25685-25704, `03_lava_intensa` em 25705-25724 e `terreno_marrom_com_lava` em 25725-25744. Cada novo item preserva exatamente as propriedades DAT, grupo e flags OTB, nome XML e layout estatico 32x32 da referencia correspondente; somente a sprite foi substituida pelo recolor fornecido. Foram acrescentados 80 sprites (278218-278297). As 80 reexportacoes coincidiram pixel a pixel com as fontes, o mapa permaneceu inalterado e servidor, RME, clients desktop/mobile e NWO-STUDIO foram sincronizados. Backup imutavel: `versions/20261023-181700-174237/`. Fontes e manifesto: `importados/lava-recolors-10058-10077-20261023/`. Relatorios principais: `reports/import-lava-recolors-10058-10077-dry-run-20261023.json`, `reports/import-lava-recolors-10058-10077-20261023.json`, `reports/pixel-qa-lava-recolors-10058-10077-20261023.json`, `reports/sync-runtime-lava-recolors-10058-10077-20261023.json` e `reports/validation-final-lava-recolors-10058-10077-20261023.json`.

- 2026-10-23: Criados 25 itens novos nos SIDs 25640-25664 / CIDs 24755-24779 como copias exatas das pecas animadas SIDs 16421-16445 / CIDs 15536-15560, preservando propriedades DAT, grupo e flags OTB, layers, patterns, transparencias e animacoes. A unica alteracao visual foi a conversao deterministica da paleta para a tonalidade profunda do SID 4608, sem redimensionamento, suavizacao ou geracao por IA. Foram acrescentados 495 sprites (277723-278217). Os clones dos SIDs 16421-16433 mantem 145 ms por frame, inclusive o clone do 16424 com o ultimo frame de 500 ms; os demais mantem 150 ms e o clone do 16437 permanece sincrono. As 25 reexportacoes coincidiram pixel a pixel com as fontes importadas, o mapa permaneceu inalterado e servidor, RME, clients desktop/mobile e NWO-STUDIO foram sincronizados. Backups imutaveis: `versions/20261023-154211-358190/` e `versions/20261023-154303-496038/`. Fontes e manifestos: `importados/water-cliffs-deep-20261023/`. Relatorios principais: `reports/import-water-cliffs-deep-dry-run-20261023.json`, `reports/import-water-cliffs-deep-20261023.json`, `reports/timing-water-cliffs-deep-20261023.json`, `reports/pixel-qa-water-cliffs-deep-20261023.json`, `reports/sync-runtime-water-cliffs-deep-20261023.json` e `reports/validation-final-water-cliffs-deep-20261023.json`.

- 2026-10-23: Corrigida a tonalidade da agua da borda SID 25604 / CID 24719 para usar a mesma paleta escura aprovada aplicada ao SID 25606. Foram alterados somente 12.730 pixels de agua; 16.685 pixels de pedra, 1.305 pixels transparentes, canal alpha, layout 1x2, 15 frames assincronos de 100 ms, propriedades DAT/OTB e mapa permaneceram inalterados. A reexportacao 32x960 coincidiu pixel a pixel com a fonte corrigida e o SID 25606 permaneceu identico. Backup imutavel: `versions/20261023-152725-750060/`. Fonte original, PNG importado e manifesto: `importados/water-25604-tone-20261023/`. Relatorios: `reports/recolor-water-25604-20261023.json`, `reports/import-water-25604-tone-20261023.json`, `reports/pixel-qa-water-25604-tone-20261023.json`, `reports/sync-runtime-water-25604-tone-20261023.json` e `reports/validation-final-water-25604-tone-20261023.json`.

- 2026-10-23: Criada a familia completa de transicao entre agua clara e agua profunda nos novos SIDs 25615-25639 / CIDs 24730-24754. O SID 25615 e a agua profunda animada; os SIDs 25616-25626 mais 25638 formam as 12 transicoes abertas das bordas 4644-4655; os SIDs 25627-25637 mais 25639 formam as 12 variantes junto da costa, preservando pedras e transparencia. Os 25 itens mantem frames 32x32, 15 frames a 100 ms, layers e patterns; o visual foi produzido exclusivamente pela mesclagem deterministica dos pixels canonicos com a paleta escura aprovada, em nove niveis, sem redimensionamento, suavizacao ou pixels gerados por IA. Os SIDs 25615-25626 e 25638 sao pisos nao transitaveis com as mesmas flags DAT/OTB da agua profunda SID 4608 (`unpassable` e `block_solid`, sem `custom_flag_22` nem `walkable_water`); as 12 variantes de costa mantem as propriedades das bordas correspondentes. Foram acrescentados 495 sprites, e todas as 25 reexportacoes coincidiram pixel a pixel com as fontes importadas. Servidor, RME, clients desktop/mobile e NWO-STUDIO foram sincronizados. Backups imutaveis: `versions/20261023-021657-879956/`, `versions/20261023-022513-312372/` e `versions/20261023-023311-568901/`. Fontes e manifestos: `importados/water-transitions-gradient-20261023/`, `importados/water-transition-nonwalkable-properties-20261023/` e `importados/water-transition-missing-side-20261023/`. Relatorios principais: `reports/import-water-transitions-gradient-20261023.json`, `reports/properties-water-transitions-nonwalkable-20261023.json`, `reports/import-water-transition-missing-side-20261023.json`, `reports/verify-water-transition-missing-side-pixels-20261023.json`, `reports/sync-runtime-water-transitions-complete-20261023.json` e `reports/validation-final-water-transitions-complete-20261023.json`.

- 2026-10-19: Criados os novos Guizos do Kakashi de outubro: item ativo SID 25601 / CID 24716 e item expirado SID 25602 / CID 24717, clonados integralmente dos Guizos de setembro e preservando visual estatico 32x32, propriedades empilhaveis e pixels originais. O evento foi configurado de 22/10/2026 apos o Server Save ate o fim de 24/10/2026, entregando uma unica pilha vinculada de quatro Guizos por personagem; cada unidade exige confirmacao em ate 15 segundos, concede uma hora de Double XP e nao pode ser ativada enquanto outro Double XP do evento estiver vigente. Apos o prazo, o item usado transforma-se na versao expirada e perde o vinculo. Backup imutavel: `versions/20261019-034043-805080/`. Fontes e manifesto: `importados/guizos-kakashi-outubro-20261019/`. Relatorios: `reports/import-guizos-kakashi-outubro-20261019-dry-run.json`, `reports/import-guizos-kakashi-outubro-20261019.json`, `reports/validation-final-guizos-kakashi-outubro-20261019.json`, `reports/sync-runtime-guizos-kakashi-outubro-20261019.json` e `reports/validation-post-sync-guizos-kakashi-outubro-20261019.json`.

- 2026-10-09: Criados dois itens novos e contiguos. O `Sand Gravel` SID 25599 / CID 24714 clonou integralmente as configuracoes DAT/OTB/XML do SID 17349 / CID 16464 e recebeu a nova aparencia 64x64 com `pattern_x=2` e `pattern_y=2`. O `Log Wall` SID 25600 / CID 24715 clonou as propriedades do `Rocky Terrain Wall 2` SID 25598 / CID 24713, usando a nova aparencia estatica 64x64 como uma unica peca 2x2, sem herdar os quatro patterns visuais da folha de referencia. Foram acrescentados oito sprites (276719-276726); as duas reexportacoes coincidiram pixel a pixel com as fontes, os registros antigos foram preservados e o mapa permaneceu inalterado. Servidor, RME, clients desktop/mobile e NWO-STUDIO foram sincronizados. Backup imutavel: `versions/20261009-164420-354544/`. Fontes, manifesto e reexportacoes: `importados/new-sand-gravel-toco-20261009/`. Relatorios: `reports/import-new-sand-gravel-toco-dry-run-20261009.json`, `reports/import-new-sand-gravel-toco-20261009.json`, `reports/export-new-sand-gravel-toco-20261009.json`, `reports/sync-runtime-new-sand-gravel-toco-20261009.json` e `reports/validation-final-new-sand-gravel-toco-20261009.json`.

- 2026-10-09: Os cinco metadados OTML (`items.otml`, `creatures.otml`, `effects.otml`, `missiles.otml` e `things.otml`) passaram a integrar explicitamente a baseline canonica do NWO-ASSETS e a publicacao transacional do `sync-runtime`. As versoes atuais de `creatures.otml` e `effects.otml`, ja identicas entre desktop e mobile e contendo as configuracoes mais recentes, foram promovidas para a baseline; os cinco arquivos foram sincronizados e tiveram os hashes conferidos no desktop, mobile e `NWO-STUDIO/assets/things`. No Studio foram corrigidas as divergencias de `creatures.otml`, `effects.otml` e `things.otml`; `items.otml` e `missiles.otml` ja estavam iguais. A rotina, sua documentacao e o `AGENTS.md` foram atualizados, com cobertura de publicacao e rollback; os 93 testes automatizados passaram. Relatorios: `reports/sync-runtime-studio-otml-dry-run-20261009.json`, `reports/sync-runtime-studio-otml-20261009.json` e `reports/validation-final-studio-otml-20261009.json`.

- 2026-10-09: As 16 pecas decorativas de pedra SID 12372-12387 / CID 11495-11510 foram convertidas em itens realmente passiveis. Foram removidas `block_missile` e `block_pathfind` do DAT e `block_projectile` e `block_pathfind` do OTB, preservando `unmoveable`, offset, elevacao, `has_height`, aparencias e todas as demais propriedades. A mudanca corrige a protecao indevida por linha de visao observada em `{x=2179,y=704,z=10}` e abrange as 77 ocorrencias da familia existentes no mapa sem modificar o OTBM. As 16 reexportacoes permaneceram byte a byte identicas, o SPR ficou inalterado e servidor, RME, clients desktop/mobile e NWO-STUDIO foram sincronizados. Backup imutavel: `versions/20261009-153953-196545/`. Manifesto e reexportacoes em `importados/decorative-stone-passable-20261009/`. Relatorios: `reports/properties-decorative-passable-12372-12387-20261009.json`, `reports/position-after-decorative-passable-2179-704-10-20261009.json`, `reports/export-decorative-passable-12372-12387-after-20261009.json`, `reports/validation-final-decorative-passable-12372-12387-20261009.json` e `reports/sync-runtime-decorative-passable-12372-12387-20261009.json`.

- 2026-10-09: O `sync-runtime` passou a publicar de forma transacional a baseline canonica tambem em `NWO-STUDIO/assets`: OTB/XML em `assets/items`, DAT/SPR/OTFI em `assets/things/1098` e `mapanovo.otbm` em `assets/world`. A rotina agora recria e testa `assets/things/1098.rar` com o mesmo conteudo do `860.rar` e `assets/world/mapanovo.rar` contendo somente o mapa, incluindo verificacao de hashes e rollback integrado. O Studio foi atualizado para a baseline atual (276718 sprites); seus XMLs auxiliares e demais recursos exclusivos foram preservados. A obrigatoriedade foi registrada no `AGENTS.md`. Relatorios: `reports/validation-before-studio-sync-20261009.json`, `reports/sync-runtime-studio-dry-run-20261009.json`, `reports/sync-runtime-studio-20261009.json` e `reports/validation-final-studio-sync-20261009.json`.

- 2026-10-08: Corrigida a importacao das duas folhas `patternX4` que haviam sido combinadas por engano. O Rocky Terrain Wall SID 25577 / CID 24692 agora contem exclusivamente `patternX4_item_1038_.png`, em layout 64x64 com `pattern_x=4` e `pattern_z=1`. `patternX4_2.png` foi criado como item independente `Rocky Terrain Wall 2`, no novo SID 25598 / CID 24713, clonando todas as propriedades DAT/OTB/XML do 25577 e usando o mesmo layout 64x64 com quatro patterns horizontais. Foram acrescentados 16 sprites (275463-275478); as duas reexportacoes coincidiram pixel a pixel com suas respectivas fontes e o mapa permaneceu inalterado. Backups imutaveis: `versions/20261008-205157-147553/` e `versions/20261008-205312-294491/`. Fontes, manifestos e reexportacoes em `importados/split-patternx4-20261008/`. Relatorios: `reports/repair-patternx4-25577-20261008.json`, `reports/import-patternx4-2-25598-20261008.json`, `reports/export-split-patternx4-20261008.json`, `reports/validation-final-split-patternx4-20261008.json` e `reports/sync-runtime-split-patternx4-20261008.json`.

- 2026-10-08: Criados 23 itens novos nos SIDs 25575-25597 / CIDs 24690-24712: 16 pecas de terreno rochoso com layouts e patterns das referencias declaradas, cinco baus decorativos Kijin/auras e dois expositores pequenos de pergaminhos para houses. As duas folhas do CID 1038 foram unidas deterministicamente em um unico item 2x2 com `pattern_x=4` e `pattern_z=2`. Os expositores formam um par giratorio 25596/25597, bloqueiam passagem, sao moveis e carregaveis, nao sao containers e usam `forceSerialize`. A Outfit 1012 do Alma Afogada Boss foi substituida pela versao com foice, preservando dois frame groups, quatro direcoes, oito frames por grupo e os tempos existentes de 100 ms no grupo parado e 300 ms no grupo de movimento. Foram acrescentados 345 sprites (275118-275462), e todas as reexportacoes coincidiram pixel a pixel com as fontes. `skill_tubarao-Sheet.png` e toda a pasta `bolha/` permaneceram intocados em `sprites/`. Backups imutaveis: `versions/20261008-203539-385455/`, `versions/20261008-203645-415962/` e `versions/20261008-203724-866843/`. Fontes, manifestos e reexportacoes em `importados/terrain-chests-displays-alma-20261008/`. Relatorios: `reports/import-new-items-terrain-chests-displays-20261008.json`, `reports/properties-scroll-displays-20261008.json`, `reports/replace-alma-afogada-outfit-1012-20261008.json`, `reports/export-terrain-chests-displays-20261008.json`, `reports/export-alma-afogada-outfit-1012-20261008.json`, `reports/sync-runtime-terrain-chests-displays-alma-20261008.json` e `reports/validation-final-terrain-chests-displays-alma-20261008.json`.

- 2026-10-05: O item existente SID 14614 / CID 13735 foi renomeado de `BP Twitch` para `Twitch Backpack` e convertido de item empilhavel generico para backpack equipavel de 30 slots, sem peso configurado, seguindo o comportamento funcional de container da Zabuza Backpack. A sprite exclusiva estatica 32x32 e o Sprite ID 260663 foram preservados; o SPR e o mapa permaneceram inalterados. Fontes e manifesto em `importados/twitch-backpack-20261005/`. Backups imutaveis: `versions/20261005-215157-398979/`, `versions/20261005-215249-249040/` e `versions/20261005-215358-779813/`. Relatorios: `reports/repair-twitch-backpack-20261005.json`, `reports/validation-final-twitch-backpack-20261005.json` e `reports/sync-runtime-twitch-backpack-20261005.json`.

- 2026-10-04: Corrigida a incompatibilidade de carregamento causada pela Outfit ID 1028. O SPR estava estruturalmente valido, mas a configuracao temporaria de 8 frames em cada frame group fazia a outfit 10x10 somar 6.400 referencias, acima do limite original de 4.096 sprites por thing type dos clients. Sem alterar nenhum limite do PC ou mobile, a 1028 foi reduzida para 2 frames de `idle` e 2 de `walk` a 100 ms, totalizando 1.600 referencias. Foram acrescentados 64 sprites (275054-275117), e a reexportacao coincidiu pixel a pixel com a fonte. O validador passou a somar todos os frame groups de cada registro para impedir recorrencia. Backup imutavel: `versions/20261004-200425-036400/`. Fonte e manifesto em `importados/kuroari-1028-idle2-walk2-20261004/`. Relatorios: `reports/import-kuroari-1028-idle2-walk2-20261004.json`, `reports/export-kuroari-1028-idle2-walk2-20261004.json`, `reports/validation-final-kuroari-1028-idle2-walk2-20261004.json` e `reports/sync-runtime-kuroari-1028-idle2-walk2-retry-20261004.json`.

- 2026-10-04: Corrigidos os frame groups das outfits de recast das marionetes do Kankuro. A Outfit ID 1026 agora reutiliza seus tres quadros de caminhada duas vezes em cada grupo, resultando em 6 frames de `idle` e 6 de `walk` a 75 ms, com a flag DAT `animate_always` ativa. A Outfit ID 1028 passou a ter 8 frames de `idle` pela repeticao da pose atual e 8 de `walk` pela repeticao alternada dos dois quadros existentes, todos a 100 ms. A Outfit ID 1529 foi corrigida para o mesmo modelo estrutural da 1520, com 8 frames de `idle` a 100 ms e 8 de `walk` a 300 ms, substituindo a configuracao intermediaria 1/16. Foram acrescentados 1.136 sprites (273918-275053), e as reexportacoes das tres outfits coincidiram pixel a pixel com as folhas importadas. O `import-outfits` ganhou suporte testado a duracoes distintas por frame group e a adicao segura da flag `animate_always`. Backup imutavel: `versions/20261004-191805-016070/`. Fontes e manifesto em `importados/kankuro-puppet-frame-groups-20261004/`. Relatorios: `reports/import-kankuro-outfit-frame-fix-20261004.json`, `reports/export-kankuro-outfits-after-frame-fix-20261004.json`, `reports/validation-final-kankuro-outfit-frame-fix-20261004.json` e `reports/sync-runtime-kankuro-outfit-frame-fix-20261004.json`.

- 2026-10-04: Corrigida a Outfit ID 1529 usada no recast do E3 do Kankuro. A aparencia deixou de ser uma animacao continua de um unico grupo e passou a ter os frame groups normais de criatura: uma pose `idle` e 16 quadros de `walk` a 100 ms, ambos com quatro direcoes reais, preservando layout 3x3, propriedades e pixels originais. Foram acrescentados 476 sprites (273442-273917). Backup imutavel: `versions/20261004-184837-699506/`. Fonte efetivamente importada e manifesto em `importados/sanshou-e3-idle-walk-20261004/`. Relatorios: `reports/import-sanshou-e3-idle-walk-20261004.json`, `reports/export-sanshou-e3-idle-walk-20261004.json`, `reports/sync-runtime-sanshou-e3-idle-walk-20261004.json` e `reports/validation-final-sanshou-e3-idle-walk-20261004.json`.

- 2026-10-04: Revertido no servidor o ajuste visual recente do E4 do Sasuke. A skill voltou a disparar somente o Effect ID 1339 e o impacto voltou ao atraso original de 490 ms; os Effect IDs 63 e 64 permanecem importados nos assets, mas nao sao mais utilizados pelo E4. Nenhum DAT, SPR, OTB ou OTBM foi alterado nesta reversao.

- 2026-10-04: Corrigida a Outfit ID 1028, usada na parte 2 do recast do E2 do Kankuro, que estava registrada como uma unica animacao. Ela agora possui dois frame groups normais de criatura: uma pose `idle` e duas poses de `walk` a 100 ms, ambas com quatro direcoes, preservando o canvas 10x10 e o alinhamento visual anterior. A Outfit ID 1026, usada no recast do E1, foi auditada e ja estava correta com grupos `idle` e `walk`, quatro direcoes e tres frames de caminhada a 75 ms; nenhuma alteracao foi aplicada nela. O `import-outfits` ganhou suporte testado ao campo `frames_per_group` para reconstruir com seguranca layouts `idle/walk`. Foram acrescentados 48 sprites (273394-273441). Backup imutavel: `versions/20261004-173109-095300/`. Fonte e manifesto em `importados/kuroari-e2-part2-walk-20261004/`. Relatorios: `reports/import-kuroari-e2-part2-walk-20261004.json`, `reports/export-kuroari-e2-part2-walk-20261004.json`, `reports/sync-runtime-kuroari-e2-part2-walk-20261004.json` e `reports/validation-final-kuroari-e2-part2-walk-20261004.json`.

- 2026-10-04: Criados tres toys Kijin estaticos 32x32 como itens novos, clonando as configuracoes do Easter Toy SID 25052 e removendo explicitamente a rotacao no DAT, OTB e XML: Kurenai Kijin Toy (SID 25572 / CID 24687), Shino Kijin Toy (SID 25573 / CID 24688) e Kimimaro Kijin Toy (SID 25574 / CID 24689). As recompensas premium do Passe de Batalha foram configuradas respectivamente nos niveis 22, 38 e 49 e os tres toys sao entregues como itens livres, sem vinculo ao personagem. Foram acrescentados tres sprites (273391-273393), e as reexportacoes coincidiram pixel a pixel com os PNGs. O `import-cloned-items` passou a aceitar que uma unica referencia origine varios clones no mesmo manifesto, mantendo destinos e fontes visuais exclusivos. Backups imutaveis: `versions/20261004-025036-614966/` e `versions/20261004-025138-586940/`. Fontes, manifestos e reexportacoes em `importados/kijin-toys-20261004/`. Relatorios: `reports/import-kijin-toys-20261004.json`, `reports/properties-kijin-toys-no-rotation-20261004.json`, `reports/export-kijin-toys-20261004.json`, `reports/sync-runtime-kijin-toys-20261004.json` e `reports/validation-final-kijin-toys-20261004.json`.

- 2026-10-04: Substituidas somente as aparencias das partes 1 e 3 da animacao de captura do Kuroari, nas Outfit IDs 1027 e 1029. A parte 1 recebeu 9 frames e a parte 3 recebeu 8 frames, ambas a 100 ms por frame; a parte 2 (Outfit ID 1028) e a logica da skill permaneceram inalteradas. Os PNGs originais 288x288 por frame foram centralizados deterministicamente em canvas 320x320 com margem transparente de 16 pixels e repetidos nas quatro direcoes, sem redimensionamento ou suavizacao. Foram acrescentados 572 sprites (272819-273390), e as reexportacoes coincidiram pixel a pixel com as folhas importadas. Backup imutavel: `versions/20261004-023427-962817/`. Fontes, folhas efetivamente importadas, manifesto e reexportacoes em `importados/kuroari-e2-parts-1-3-replace-20261004/`. Relatorios: `reports/replace-kuroari-e2-parts-1-3-20261004.json`, `reports/export-kuroari-e2-parts-1-3-replace-20261004.json`, `reports/sync-runtime-kuroari-e2-parts-1-3-replace-20261004.json` e `reports/validation-final-kuroari-e2-parts-1-3-replace-20261004.json`.

- 2026-10-04: Substituida a aparencia do Kankuro Fragment (SID 17260 / CID 16375) pelo PNG `KANKURO.png`. Criadas as Kankuro Statues rotacionaveis nos novos SIDs 25570-25571 / CIDs 24685-24686, clonando integralmente as propriedades das duas orientacoes da Neji Statue e trocando apenas sprites, nomes e vinculos `rotateTo`; dentro de houses, 100 fragmentos montam a primeira orientacao e qualquer orientacao volta a 100 fragmentos. Importada tambem a Outfit ID reservada 1529 para o recast do E3 do Kankuro, com layout 3x3, quatro direcoes, 16 frames a 100 ms e metadados sincronizados no PC/mobile. O recast continua exigindo proximidade, consome o summon Sanshou, transforma Kankuro integralmente na outfit 1529 durante os cinco segundos de protecao e restaura sua outfit completa ao terminar ou ao usar o E4. Foram acrescentados 457 sprites (272362-272818); todas as reexportacoes coincidiram pixel a pixel com as fontes e o mapa permaneceu inalterado. Backups imutaveis: `versions/20261004-021249-661261/`, `versions/20261004-021408-790342/` e `versions/20261004-021459-710453/`. Fontes, manifestos e reexportacoes em `importados/kankuro-fragment-e3-statues-20261004/`. Relatorios: `reports/import-kankuro-fragment-sprite-20261004.json`, `reports/import-kankuro-statues-20261004.json`, `reports/import-sanshou-e3-outfit-1529-20261004.json`, `reports/export-kankuro-fragment-statues-20261004.json`, `reports/export-sanshou-e3-outfit-1529-20261004.json`, `reports/sync-runtime-kankuro-fragment-e3-statues-20261004.json` e `reports/validation-final-kankuro-fragment-e3-statues-20261004.json`.

- 2026-10-03: Ajustada a outfit 1026 do recast do E1 do Kankuro de 100 ms para 75 ms em cada um dos tres frames animados, reduzindo o ciclo de 300 ms para 225 ms. Layout 3x3, dois frame groups, quatro direcoes, Sprite IDs, pixels, modo de animacao e SPR foram preservados. O editor de duracoes ganhou suporte seguro a outfits com exatamente um frame group animado, coberto por testes. Manifesto em `importados/karasu-e1-recast-75ms-20261003/`; backup imutavel em `versions/20261003-205033-965040/`. Alteracao, reexportacao, validacao profunda e sincronizacao com PC/mobile aprovadas em `reports/animation-karasu-e1-recast-75ms-20261003.json`, `reports/export-karasu-e1-recast-75ms-20261003.json`, `reports/validation-final-karasu-e1-recast-75ms-20261003.json` e `reports/sync-runtime-karasu-e1-recast-75ms-20261003.json`.

- 2026-10-03: A Kijin Backpack existente (SID 14638 / CID 13759) recebeu a nova aparencia animada `bag_kinjin2_animado.png`, com 12 frames verticais de 32x32 a 100 ms. O SID 14640 / CID 13761 foi convertido em `Oni Backpack`, container comum de 40 slots com peso 1800, removendo as antigas propriedades de item empilhavel e de uso e importando `bag_kinjin1.png` como aparencia estatica 32x32. A unica ocorrencia preexistente do SID 14640 no mapa, em `{x=895,y=2015,z=7}`, foi preservada e agora representa a Oni Backpack; o OTBM permaneceu byte a byte inalterado. As duas reexportacoes coincidiram pixel a pixel com as fontes. Backups imutaveis: `versions/20261003-192735-679593/`, `versions/20261003-192818-987499/` e `versions/20261003-192904-672340/`. Fontes, manifestos e reexportacoes em `importados/kijin-oni-backpacks-20261003/`. Relatorios: `reports/import-oni-backpack-sid14640-20261003.json`, `reports/properties-oni-backpack-sid14640-20261003.json`, `reports/replace-kijin-backpack-animated-20261003.json`, `reports/export-kijin-oni-backpacks-20261003.json`, `reports/sync-runtime-kijin-oni-backpacks-20261003.json` e `reports/validation-final-kijin-oni-backpacks-20261003.json`.

- 2026-10-02: Importada e liberada a skin `Kimimaro Kijin` na Outfit ID reservada 1522. O sheet 256x1024 usa a estrutura da Kimimaro Shippuden 324, com dois frame groups, layout 2x2, quatro direcoes e oito frames por grupo; foram acrescentados 256 sprites (272093-272348), e as duas reexportacoes coincidiram pixel a pixel com a fonte. A recompensa premium do nivel 50 do Passe de Batalha foi ativada com a storage 89078; a skin permanece oculta das lojas, vinculada a vocacao 24 e recebeu `name-displacement: -44 -26`. O tema vermelho Kijin foi aplicado aos efeitos e ao dano no servidor, client PC e mobile, incluindo as layers 94/95 do E1 e os efeitos manuais e attached da E3/E4 do Kimimaro. Fonte, manifesto e reexportacoes em `importados/kimimaro-kijin-1522-20261002/`. Backup imutavel: `versions/20261002-164351-540244/`. Relatorios: `reports/import-kimimaro-kijin-1522-20261002.json`, `reports/export-kimimaro-kijin-1522-20261002.json`, `reports/sync-runtime-kimimaro-kijin-1522-20261002.json` e `reports/validation-final-kimimaro-kijin-1522-20261002.json`.

- 2026-10-02: Importadas as outfits animadas 1027, 1028 e 1029 para as tres etapas do E2 do Kankuro: captura do Kuroari com 9 frames, contencao com 2 frames e finalizacao com Karasu com 8 frames. As folhas usam canvas 10x10, quatro direcoes identicas e 100 ms por frame; foram acrescentados 612 sprites (271481-272092). O `import-outfits` passou a permitir que uma outfit reservada clone uma referencia de um frame group com outra quantidade de frames, preservando estrutura e timing. Fontes, folhas efetivamente importadas e manifesto em `importados/kuroari-e2-20261002/`. Backup imutavel: `versions/20261002-042827-342526/`. Reexportacao, validacao profunda e sincronizacao servidor/RME/PC/mobile aprovadas em `reports/import-kuroari-e2-20261002.json`, `reports/export-kuroari-e2-20261002.json`, `reports/validation-post-sync-kuroari-e2-20261002.json` e `reports/sync-runtime-kuroari-e2-20261002.json`.

- 2026-10-02: O item existente SID 14625 / CID 13746 foi renomeado para `Dungeon Energy Potion` e passou a recuperar exatamente 20 pontos de energia de dungeon por uso, respeitando o limite do jogador. O Passe de Batalha passou a entregar esse item nos niveis 4, 8, 21, 37 e 43 e a usar a Stamina Potion correta SID 14634 / CID 13755 nos niveis 16 e 32. Aparencias, DAT, SPR e propriedades OTB permaneceram inalteradas. Relatorios: `reports/export-battlepass-potions-20261002.json`, `reports/validation-final-battlepass-potions-20261002.json` e `reports/sync-runtime-battlepass-potions-20261002.json`.

- 2026-10-01: Renomeados os itens existentes SID 14416 / CID 13539, SID 14417 / CID 13540 e SID 14418 / CID 13541 para `Esferas de Chakra`, `Resíduos de Chakra` e `Fragmentos de Chakra`, respectivamente, preservando aparencias animadas, DAT, SPR e propriedades OTB. O Passe de Batalha passou a usar diretamente o visual do SID 14416 na recompensa de Esfera de Upgrade. Relatorios: `reports/export-chakra-resources-20261001.json`, `reports/validation-final-battlepass-chakra-spheres-20261001.json` e `reports/sync-runtime-battlepass-chakra-spheres-20261001.json`.

- 2026-10-01: Importada a outfit reservada 1026 para a animacao de recast do Karasu no E1 do Kankuro. A folha original RGBA 384x288 foi preservada como tres frames direcionais 3x3 e recebeu deterministicamente um grupo parado com copia exata do primeiro frame, resultando em dois frame groups `[1, 3]`, quatro direcoes e 100 ms por frame animado. O E1 troca temporariamente o summon para a outfit 1026 durante o giro e restaura sua outfit original ao terminar, sem remover o Karasu do campo. O `import-outfits` passou a aceitar sobrescrita isolada da duracao em outfits reservadas com multiplos grupos. Fontes e manifesto em `importados/karasu-e1-recast-20261001/`; reexportacao em `export/karasu-e1-20261001/`. Backup imutavel: `versions/20261001-005736-631829/`. Relatorios: `reports/import-karasu-e1-outfit-1026-20261001.json`, `reports/export-karasu-e1-outfit-1026-20261001.json`, `reports/validation-final-karasu-e1-20261001.json` e `reports/sync-runtime-karasu-e1-20261001.json`.

- 2026-09-30: Criado o item animado Volcao P no SID 25569 / CID 24684. As propriedades DAT e OTB foram clonadas do SID 25457 / CID 24572, com a unica diferenca funcional necessaria sendo a ativacao da flag de animacao. A folha `Volcao_-_P.png` foi importada como 10 frames de 64x64 a 100 ms, acrescentando 40 sprites (271297-271336). A reexportacao 64x640 coincidiu pixel a pixel com a fonte; o mapa permaneceu inalterado. Fonte, manifesto e reexportacao em `importados/volcao-p-20260930/`; copia de conferencia em `export/volcao-p-20260930/`. Backup imutavel: `versions/20260930-174253-702548/`. Relatorios: `reports/import-volcao-p-20260930.json`, `reports/export-volcao-p-20260930.json`, `reports/sync-runtime-volcao-p-20260930.json` e `reports/validation-final-volcao-p-20260930.json`.

- 2026-09-30: Criados os sete itens novos da Parede Iwagakure nos SIDs 25562-25568 / CIDs 24677-24683, clonando respectivamente todas as propriedades DAT/OTB/XML das paredes 13667-13673 e substituindo somente as aparencias pelas novas artes. A correspondencia H, V, quina superior, quina, quina baixa, H baixa e V baixa foi confirmada por mascaras alfa identicas às referencias. Foram acrescentados 23 sprites (271274-271296); os itens antigos e o mapa permaneceram inalterados, e a reexportacao dos sete novos itens coincidiu pixel a pixel com os PNGs. O `import-cloned-items` passou a clonar tambem definicoes `items.xml`, inclusive origens declaradas em intervalos. Fontes e manifesto em `importados/parede-iwagakure-20260930/`, PNGs de conferencia em `export/parede-iwagakure-20260930/`. Backup imutavel: `versions/20260930-151724-667892/`. Relatorios: `reports/import-parede-iwagakure-20260930.json`, `reports/export-parede-iwagakure-20260930.json`, `reports/sync-runtime-parede-iwagakure-20260930.json` e `reports/validation-final-parede-iwagakure-20260930.json`.

- 2026-09-30: Importadas quatro outfits reservadas para as marionetes do Kankuro: Karasu em 1022 e Kuroari em 1023 com layout 2x2, Sanshou em 1024 e sua placa em 1025 com layout 3x3. Todas preservam dois frame groups, quatro direcoes e oito frames por grupo; a placa foi registrada exclusivamente como `layer2` do summon Sanshou. Tambem foram criados os summons-base `Kankuro Karasu`, `Kankuro Kuroari` e `Kankuro Sanshou`, alem dos bosses-base `Adorador Shukaku Boss` (1011) e `Mestre Ninja Boss` (1021), sem ataques, loot ou mecanicas antecipadas. Fontes, manifesto e reexportacoes em `importados/kankuro-puppets-20260930/`. Backup imutavel: `versions/20260930-030102-355550/`. Importacao, validacao profunda e sincronizacao com servidor, RME, PC e mobile aprovadas em `reports/import-kankuro-puppets-20260930.json`, `reports/export-kankuro-puppets-20260930.json`, `reports/validation-final-kankuro-puppets-20260930.json` e `reports/sync-runtime-kankuro-puppets-20260930.json`.

- 2026-09-27: Os Effect IDs 63 e 64 foram substituidos pelas duas camadas sincronizadas do novo Kirin do E4 do Sasuke. Cada efeito usa uma folha RGBA de 320x10240, layout 10x10, 32 frames a 75 ms, opacidade integral e deslocamento 90 89 herdado do efeito 1339 substituido. O E4 agora envia os dois efeitos simultaneamente e aplica impacto, dano e tremor apos 525 ms, equivalentes aos sete frames que definiam o ponto de impacto da animacao. Fontes, manifestos, reexportacoes e contatos de QA em `importados/sasuke-e4-effects-63-64-20260927/`. Backups imutaveis: `versions/20260927-180906-487983/` e `versions/20260927-182338-641098/`. Relatorios: `reports/import-sasuke-e4-effects-63-64-20260927.json`, `reports/durations-sasuke-e4-effects-75ms-20260927.json`, `reports/export-sasuke-e4-effects-final-20260927.json`, `reports/sync-runtime-sasuke-e4-effects-75ms-20260927.json` e `reports/validation-sasuke-e4-effects-75ms-final-20260927.json`.

- 2026-09-27: O SID 17260 / CID 16375, anteriormente `Crystal wall` e sem ocorrencias no mapa ou referencias funcionais, foi convertido em `Kankuro Fragment`. A aparencia estatica 32x32 foi copiada do Orochimaru Fragment SID 17251, e as propriedades DAT/OTB foram alinhadas ao padrao empilhavel e carregavel dos fragmentos. Kankuro recebeu a storage 2030 e foi registrado nas listas geral, de Atirador e de desbloqueio por 100 fragmentos. A ferramenta de propriedades passou a aceitar a remocao segura de propriedades DAT conhecidas com payload, sem permitir sua criacao ou alteracao numerica. Fontes, manifestos, auditoria e reexportacao em `importados/kankuro-fragment-17260-20260927/`. Backups imutaveis: `versions/20260927-175412-901444/` e `versions/20260927-175639-845941/`. Relatorios principais: `reports/import-kankuro-fragment-17260-20260927.json`, `reports/properties-kankuro-fragment-17260-20260927.json`, `reports/pixel-qa-kankuro-fragment-17260-20260927.json`, `reports/sync-runtime-kankuro-fragment-17260-20260927.json` e `reports/validation-kankuro-fragment-final-20260927.json`.

- 2026-09-27: Importadas 16 aparencias de estatuas de personagens: a dupla existente do Neji foi preservada visualmente nos SIDs 14811/14812 e foram criadas as duplas rotacionaveis de Hinata (7404/7409), Kabuto (7430/7434), Kakashi (7435/7439), Kiba (7440/7443), Kimimaro (7450/7457), Shino (7459/7460) e Zabuza (7461/7462). Os 14 SIDs reutilizados tinham vinculo OTB exclusivo, nao estavam presentes nos 7.824.286 tiles do mapa e nao possuiam referencias funcionais no projeto. As propriedades foram alinhadas ao padrao das estatuas existentes e os fragmentos correspondentes foram registrados para criacao dentro de houses e reversao em 100 fragmentos. Fontes, manifestos, auditoria e reexportacoes em `importados/character-statues-20260927/`. Backups imutaveis: `versions/20260927-154650-774883/` e `versions/20260927-154739-780946/`. Relatorios principais: `reports/import-character-statues-20260927.json`, `reports/properties-character-statues-20260927.json`, `reports/world-usage-new-statue-targets-20260927.json`, `reports/pixel-qa-character-statues-20260927.json`, `reports/sync-runtime-character-statues-20260927.json` e `reports/validation-character-statues-final-20260927.json`.

- 2026-09-27: Substituidas somente as aparencias dos itens ativos SID/CID 7411, 7426, 7429 e 7458 pelos PNGs correspondentes, preservando propriedades DAT/OTB, nomes XML e configuracoes de armas/equipamento. O Mestre Ninja foi importado como boss na Outfit ID 1021, usando a estrutura 2x2 da Outfit 15, com quatro direcoes, dois frame groups e oito frames por grupo. Fontes, manifestos, auditoria e reexportacoes em `importados/items-7411-7458-mestre-ninja-20260927/`. Backups imutaveis: `versions/20260927-152908-903063/` e `versions/20260927-152952-063350/`. Relatorios: `reports/import-items-7411-7426-7429-7458-20260927.json`, `reports/import-mestre-ninja-outfit-1021-20260927.json`, `reports/pixel-qa-items-7411-7458-mestre-ninja-20260927.json`, `reports/validation-items-7411-7458-mestre-ninja-final-20260927.json` e `reports/sync-runtime-items-7411-7458-mestre-ninja-20260927.json`.

- 2026-09-27: Importados 19 itens estaticos nos SIDs 14607-14625 / CIDs 13728-13746: bloods das cinco vilas, Bola de Cristal do Kage, Chakra Pouch, BP Twitch, Sardinha, seis TPs, Peixe-Gato, Prata, Cobre e DG Stamina Potion. As propriedades DAT/OTB reservadas foram preservadas e somente aparencias, SpriteHash e nomes XML foram atualizados. Importados tambem 10 bosses nas outfits 1011-1020; nove usam layout 2x2 e Sand Disaster usa 3x3, todos com dois grupos direcionais e oito frames por grupo. A tentativa inicial nas outfits 38-47 foi revertida antes da sincronizacao e esses IDs voltaram a ter zero sprites. Auditoria, fontes, manifestos e reexportacoes em `importados/bloods-items-boss-outfits-20260927/`. Backups imutaveis: `versions/20260927-151553-809808/`, `versions/20260927-151635-308566/`, `versions/20260927-152122-100016/` e `versions/20260927-152207-918736/`. Relatorios principais: `reports/import-items-bloods-etc-20260927.json`, `reports/import-boss-outfits-1011-1020-20260927.json`, `reports/pixel-qa-bloods-bosses-20260927.json`, `reports/validation-bloods-bosses-final-20260927.json` e `reports/sync-runtime-bloods-bosses-20260927.json`.

- 2026-09-27: Importadas as outfits reservadas do Kankuro: classica/kid no Outfit ID 37 e adulta/Shippuden no Outfit ID 337, usando como referencias estruturais as outfits 15 e 315 do Deidara. As folhas RGBA 256x1024 preservaram dois frame groups, layout 2x2, quatro direcoes, oito frames por grupo e 100 ms por frame; foram acrescentados 512 sprites (260144-260655). Fontes, manifesto e PNGs reexportados em `importados/kankuro-outfits-20260927/`. Backup imutavel: `versions/20260927-142831-818267/`. Importacao, reexportacao, validacao profunda e sincronizacao com servidor, RME, PC e mobile aprovadas em `reports/import-kankuro-outfits-20260927.json`, `reports/export-kankuro-imported-20260927.json`, `reports/validation-kankuro-outfits-20260927.json` e `reports/sync-runtime-kankuro-outfits-20260927.json`.

- 2026-09-24: O item reservado SID 14606 / CID 13727 passou a ser o `Ticket de Troca de Classe`, com novo sprite estatico 32x32 e descricao do intercambio integral de nivel/experiencia entre duas classes. A importacao preservou as propriedades DAT/OTB existentes e acrescentou somente a nova aparencia ao SPR. Fonte, PNG reexportado e manifesto: `importados/class-xp-swap-20260924/`. Backup imutavel: `versions/20260924-021825-007839/`. Importacao, validacao profunda, reexportacao e sincronizacao com servidor, RME e runtime do client aprovadas em `reports/import-class-xp-swap.json`, `reports/validation-class-xp-swap-final.json`, `reports/export-class-xp-swap-final.json`, `reports/sync-runtime-class-xp-swap.json` e `reports/validation-class-xp-swap-post-sync.json`.

- 2026-09-21: Reutilizados os itens reservados SID 24131 / CID 23246 e SID 24132 / CID 23247 para os novos Kakashi's Guizos de setembro. Os visuais foram copiados respectivamente dos Guizos SID 25244 / CID 24359 e SID 25245 / CID 24360, em PNG estatico 32x32, e os destinos receberam as propriedades DAT/OTB de itens carregaveis e empilhaveis. A varredura integral confirmou que os SIDs 24131/24132 nao estavam presentes no mapa. Fontes e manifestos: `importados/guizos-kakashi-setembro-20260921/`. Backups: `versions/20260921-190200-322170/` e `versions/20260921-190237-776371/`. Relatorios: `reports/export-guizos-setembro-20260921.json`, `reports/import-guizos-kakashi-setembro-20260921.json`, `reports/properties-guizos-kakashi-setembro-20260921.json`, `reports/export-guizos-kakashi-setembro-final-20260921.json`, `reports/validation-final-guizos-kakashi-setembro-20260921.json` e `reports/sync-runtime-guizos-kakashi-setembro-20260921.json`.

- 2026-09-19: Reduzidas de 14 para 10 as frames das outfits de impacto 1524, 1526 e 1528 do E3 do Zabuza, mantendo 100 ms por frame e reduzindo a animacao total de 1400 para 1000 ms. O sheet kid foi completado de 511 para 512 pixels apenas com uma coluna transparente, preservando todos os pixels originais. O `import-outfits` ganhou suporte testado para substituir a contagem e a duracao de frames em outfits existentes. Backup: `versions/20260919-143732-921480/`. Relatorios: `reports/import-zabuza-e3-golpe-10frames-20260919.json`, `reports/export-zabuza-e3-golpe-10frames-20260919.json`, `reports/validation-final-zabuza-e3-golpe-10frames-20260919.json` e `reports/sync-runtime-zabuza-e3-golpe-10frames-20260919.json`.

- 2026-09-19: Parede Wood wall SID 1050 / CID 1295 corrigida de Hook East para Hook South. No DAT, horizontal substituido por vertical; no OTB, vertical substituido por horizontal (nomes distintos entre formatos). Aparencia e demais propriedades preservadas. Backup automatico testado; validacao profunda e sincronizacao servidor/RME/PC/mobile aprovadas. Manifesto: `importados/wall-1050-hook-south-20260919.csv`. Relatorios: `reports/properties-wall-1050-hook-south-20260919.json`, `reports/validation-wall-1050-hook-south-20260919.json` e `reports/sync-wall-1050-hook-south-20260919.json`.

- 2026-09-16: Efeito 61 substituido pelo golpe do Tobirama E1 (12 frames de 192x192, 100 ms cada). E1 usa area circular de 7x7 SQM e offset 80 80. O antigo efeito 3085 foi movido para um unico disparo no M2, com offset 64 64. PNG e manifesto em `importados/`. DAT/SPR sincronizados com PC e mobile; hashes conferidos. Backup: `versions/20260916-125759-567201/`. Relatorios: `reports/import-tobirama-e1-effect61-20260916.json`, `reports/validation-tobirama-e1-effect61-20260916.json` e `reports/sync-tobirama-e1-effect61-20260916.json`.
- 2026-09-16: Ajustados os 12 frames do efeito 61 para 75 ms cada, sem alterar o SPR. Offsets atuais: 61 em 64 64, 3085 em 50 44 e attached 111 em -32 -32, no PC e mobile. Backup: `versions/20260916-152820-424925/`. Relatorios: `reports/durations-tobirama-e1-effect61-75ms-20260916.json`, `reports/validation-tobirama-effects-75ms-20260916.json` e `reports/sync-tobirama-effects-75ms-retry-20260916.json`.
- 2026-09-16: Importados 100 remakes OBD v2 da pasta `NWO SPRITES/REMAKE/tibia`, pareando os Client IDs originais em ordem numerica crescente com os Server IDs livres de uso 10051 a 10156 em ordem crescente (exceto 10087, 10091, 10127, 10130, 10150 e 10152). O primeiro par e OBD 5061 -> SID 10051/CID 9132; o ultimo e OBD 21499 -> SID 10156/CID 9238. Acrescentados 1040 sprites (255505-256544), substituidas aparencias e propriedades DAT/OTB, criadas 75 definicoes XML de nomes e retiradas 110 entradas obsoletas do catalogo gerado do servidor. Mapa inalterado, 100 PNGs de conferencia em `export/remake-tibia-20260916/`, OBDs e manifesto arquivados em `importados/remake-tibia-20260916/`. Backup: `versions/20260916-141536-358036/`. Importacao, sincronizacao de runtime e validacao profunda aprovadas nos relatorios `reports/remake-tibia-import-20260916.json`, `reports/sync-runtime-remake-tibia-20260916.json` e `reports/validation-final-remake-tibia-20260916.json`.
- 2026-09-16: Criado o tileset `Lava` em `RME 5.0/Editor/data/860/tilesets.xml`, com os 100 Server IDs importados acima. Conferido que o conjunto corresponde exatamente ao manifesto, sem duplicatas nem inclusao dos seis IDs preservados. Nenhum OTBM, DAT, SPR ou OTB foi modificado nesta etapa. Validacao: `reports/validation-rme-lava-tileset-20260916.json`.
- 2026-09-16: Item SID 23586 / CID 22701 configurado como imovel. Flag DAT `unmoveable` adicionada e bit OTB `movable` removido; aparencia e demais propriedades preservadas. Manifesto em `importados/item-23586-unmoveable-20260916.csv`, backup testado em `versions/20260916-202547-151892/`. Importacao, validacao profunda e sincronizacao com servidor, RME e clients aprovadas em `reports/properties-item-23586-unmoveable-20260916.json`, `reports/validation-final-item-23586-unmoveable-20260916.json` e `reports/sync-runtime-item-23586-unmoveable-20260916.json`.
- 2026-09-19: Elevacao da Almofada (SID 16543 / CID 15658) reduzida de 15 para 8, arredondando a metade para o inteiro mais proximo. Alterado somente o payload de elevacao do DAT; aparencia, OTB e demais assets foram preservados. Manifesto em `importados/almofada-elevation-20260919.csv`, backup testado em `versions/20260919-184754-965430/`. Validacao profunda e sincronizacao com client PC e mobile aprovadas em `reports/elevation-almofada-20260919.json`, `reports/validation-final-almofada-elevation-20260919.json` e `reports/sync-runtime-almofada-elevation-20260919.json`.
- 2026-09-20: Outfit Zabuza Oni (ID 2184) substituida pelo remake `zabusa_skin-Sheet.png` em operacao `replace`, usando a propria outfit como referencia. Preservados propriedades, dois frame groups, layout 2x2, quatro direcoes, oito frames por grupo e timings; adicionados 256 sprites (259885-260140). A reexportacao dos dois grupos reproduziu exatamente os pixels normalizados da folha original. Fonte e manifesto em `importados/zabuza-oni-remake-20260920/`, PNGs de conferencia em `export/zabuza-oni-remake-20260920/`, backup testado em `versions/20260920-230007-164555/`. Importacao, sincronizacao PC/mobile e validacao profunda aprovadas em `reports/import-zabuza-oni-remake-20260920.json`, `reports/sync-runtime-zabuza-oni-remake-20260920.json` e `reports/validation-final-zabuza-oni-remake-20260920.json`.
- 2026-09-28: Criados 154 itens novos de montanha nos intervalos SID 25408-25561 e CID 24523-24676. Cada PNG clonou as propriedades DAT/OTB do Server ID declarado no nome, usando o proprio PNG para o novo layout; sete folhas foram importadas como animacoes em grade a 100 ms. Acrescentados 2.258 sprites nao vazios (267848-270105), preservando byte a byte todos os registros DAT, nos OTB e payloads SPR anteriores. O mapa foi auditado em 7.824.286 tiles e 2.105.106 nos sem ocorrencias dos novos IDs. Os 154 itens foram reexportados e comparados frame/tile com as fontes, sem divergencias. Fontes e manifesto em `importados/montanha-20260928/`, PNGs de conferencia em `export/montanha-20260928/`, backup testado em `versions/20260928-215904-517510/`. Importacao, sincronizacao servidor/RME/PC/mobile e validacao profunda aprovadas em `reports/import-montanha-20260928.json`, `reports/sync-runtime-montanha-20260928.json` e `reports/validation-final-montanha-20260928.json`.
- 2026-09-28: Corrigido o layout de 69 dos itens de montanha acima que haviam sido interpretados como objetos gigantes ou animacoes, quando as folhas continham patterns estaticos. O SID 25538 / CID 24653, por exemplo, mudou de 4x4 sem pattern para 1x1 com `pattern_x=4` e `pattern_y=4`; as folhas de montanha 64x64 foram separadas em grids de ate 12x2 e as de piso em grids de ate 8x8. Todos os 2.258 sprites originais foram preservados e reutilizados, com `Tibia.spr` byte a byte inalterado; somente aparencias DAT, SpriteHash e flag de animacao OTB dos alvos foram corrigidos. A ferramenta ganhou `repair-item-patterns`, e `import-cloned-items` passou a aceitar `layers` e `pattern_x/y/z` explicitamente para impedir recorrencia. Os 69 PNGs reexportados reproduziram exatamente os pixels das fontes. Backup valido: `versions/20260928-221744-907496/`; a versao preventiva da tentativa abortada tambem foi preservada em `versions/20260928-221658-338333/`. Relatorios: `reports/pattern-fix-montanha-20260928.json`, `reports/export-pattern-fix-montanha-20260928.json`, `reports/sync-runtime-pattern-fix-montanha-20260928.json` e `reports/validation-final-pattern-fix-montanha-20260928.json`.
- 2026-09-28: Auditoria completa revelou que os numeros em `item_<numero>_.png` deste lote eram Client IDs, enquanto a importacao inicial os interpretou como Server IDs. Corrigidos os 154 itens SID 25408-25561 / CID 24523-24676 para serem clones exatos das referencias Client ID: propriedades DAT copiadas byte a byte, layout completo preservado (`width`, `height`, `layers`, `pattern_x/y/z`, frames e metadados), nos OTB clonados trocando somente IDs e SpriteHash e oito definicoes de rampas replicadas integralmente no `items.xml`. Antes do reparo, apenas 1/154 propriedades DAT, 141/154 layouts e 1/154 nos OTB coincidiam; a pos-auditoria confirmou 154/154 em todas as categorias e oito XMLs exatos. Os 2.258 sprites novos foram reutilizados em seus ranges originais e o `Tibia.spr` permaneceu byte a byte inalterado. Os 154 PNGs reexportados coincidiram pixel a pixel apos converter o `pattern_z` horizontal do Object Builder para a ordem DAT. Backup: `versions/20260928-223242-019263/`. Relatorios: `reports/exact-clone-fix-montanha-20260928.json`, `reports/exact-clone-audit-after-montanha-20260928.json`, `reports/pixel-qa-montanha-exact-clones-20260928.json`, `reports/export-montanha-exact-clones-20260928.json`, `reports/sync-runtime-exact-clone-fix-montanha-20260928.json` e `reports/validation-final-exact-clone-fix-montanha-20260928.json`.
- 2026-09-28: Refinada a ordem interna dos patterns dos clones exatos. As mascaras alfa confirmaram o conjunto completo de grupos em 152/154 referencias; as duas restantes possuem somente um grupo e, portanto, nao apresentam ambiguidade de ordem. Cinco folhas com `pattern_z=2` (CIDs de referencia 22135, 22141, 22142, 22143 e 22145) tiveram seus grupos recoloridos reposicionados para a mesma sequencia logica da referencia. Nenhum pixel ou bloco SPR foi alterado. Backup: `versions/20260928-224047-140187/`. Reexportacao final dos 154 itens sem divergencias em `reports/pixel-qa-montanha-exact-clones-final-20260928.json`; sincronizacao em `reports/sync-runtime-exact-pattern-order-fix-montanha-20260928.json`; validacao profunda final em `reports/validation-final-montanha-exact-clones-20260928.json`.
- 2026-09-18: Corrigidos os metadados das outfits 1523 a 1528 do E3 do Zabuza com `async-outfit` e `name-displacement: -44 -26`, mantendo DAT/SPR e pixels inalterados. As sequencias agora executam paradas; os impactos 1524/1526/1528 ocultam nick/informacoes com `hidecreatureinfo` e usam `outfit-displacement: 0 64`, como a outfit 1446 do Zabuza Impact. Metadado sincronizado manualmente nos clients PC/mobile e validado em `reports/validation-zabuza-e3-idle-final-20260918.json` e `reports/validation-zabuza-e3-impact-displacement-20260918.json`.
- 2026-09-18: Importado o novo missile direcional animado do E2 do Zabuza no Missile ID reservado 121, usando o layout 3x3 do ID 217 como referencia. A folha possui 2 frames de 288x288 a 100 ms e acrescentou 88 sprites (258017-258104), com propriedades DAT do alvo, demais registros e payload antigo do SPR preservados. A ferramenta ganhou `import-missiles`, manifesto e PNGs foram arquivados em `importados/zabuza-e2-missile-20260918/`. Backup: `versions/20260918-122043-242003/`. Relatorios: `reports/import-zabuza-e2-missile-20260918.json`, `reports/export-zabuza-e2-missile-20260918.json`, `reports/sync-runtime-zabuza-e2-missile-20260918.json` e `reports/validation-final-zabuza-e2-missile-20260918.json`.
- 2026-09-18: Substituidos os efeitos do E1 do Zabuza: Effect ID 62 pelo Water Pulse (8 frames de 160x160) e IDs 1438/1439/1440/1441 pelas animacoes Norte/Direita/Sul/Esquerda (12 frames; 224x320 ou 320x224), todos a 75 ms. O pulso recebeu deslocamento 64 64 para ficar centrado no caster, sincronizado no PC/mobile. Foram acrescentados 1000 sprites (258105-259104), preservando propriedades DAT, demais registros e payload antigo do SPR. Originais, manifesto e PNGs reexportados estao em `importados/zabuza-e1-effects-20260918/`. Backup: `versions/20260918-124030-516568/`. Relatorios: `reports/import-zabuza-e1-effects-20260918.json`, `reports/export-zabuza-e1-effects-after-20260918.json`, `reports/sync-runtime-zabuza-e1-effects-20260918.json` e `reports/validation-final-zabuza-e1-effects-20260918.json`.
- 2026-09-18: Ajustados os deslocamentos direcionais do E1 do Zabuza no catalogo canonico, PC e mobile: 1438 em 96 64, 1439 em 224 96, 1440 em 96 224 e 1441 em 64 96. DAT/SPR e pixels permaneceram inalterados.
- 2026-09-19: Atualizada a descricao da Chave de Dungeon Extra (SID 14421 / CID 13544) para informar que a nova rolagem de recompensas deve ser solicitada apos a conclusao e ainda dentro da sala do boss. Aparencia, DAT, SPR e propriedades OTB permaneceram inalteradas. Validacao profunda e sincronizacao com servidor e RME aprovadas em `reports/validation-chave-dungeon-extra-description-final.json` e `reports/sync-runtime-chave-dungeon-extra-description.json`.
- 2026-10-02: Habilitado o Kimimaro Fragment (SID 17246 / CID 16361) no Market com a flag XML `market=1`, preservando `marketInfo=Character`, aparência e propriedades DAT/OTB. O Kankuro Fragment (SID 17260 / CID 16375) foi auditado e já possuía ambas as tags necessárias, sem exigir alteração.

- 2026-10-04: Desabilitada a exposicao do Kankuro Fragment (SID 17260 / CID 16375) no Market pela remocao da flag XML `market=1`, preservando sprite, propriedades DAT/OTB e `marketInfo=Character`. Backup imutavel: `versions/20261004-032510-460670/`. Validacao profunda e sincronizacao com servidor, RME, PC e mobile aprovadas em `reports/validation-final-disable-kankuro-20261004.json` e `reports/sync-runtime-disable-kankuro-20261004.json`.

- 2026-10-08: Reabilitado o Kankuro para lancamento. O fragmento SID 17260 / CID 16375 voltou a possuir `market=1`; aparencia 32x32 e propriedades DAT/OTB foram preservadas. Validacao profunda e sincronizacao com servidor, RME e runtime do client aprovadas em `reports/validation-enable-kankuro-20261008.json` e `reports/sync-runtime-enable-kankuro-20261008.json`.

- 2026-10-09: Importado o missile direcional animado do recast do E1 do Kankuro no Missile ID reservado 118, usando o layout 3x3 do dash do Kiba (ID 214) como referencia. A folha RGBA 288x864 possui nove patterns direcionais e tres frames de 100 ms; foram acrescentados 216 sprites (275991-276206), e a reexportacao coincidiu pixel a pixel com o PNG original. O E1 deixou de usar a outfit temporaria 1026 e passou a ocultar o Karasu durante um deslocamento suave de ate 6 SQMs, com projetil 118 e dano linear de largura 3, incluindo diagonais e travessia de alvos. Fonte, manifesto e reexportacao em `importados/karasu-e1-missile-20261009/`. Backup imutavel: `versions/20261009-002310-147157/`. Importacao, validacao profunda e sincronizacao com PC/mobile aprovadas em `reports/import-karasu-e1-missile-20261009.json`, `reports/validation-final-karasu-e1-missile-20261009.json` e `reports/sync-runtime-karasu-e1-missile-20261009.json`.

- 2026-10-09: Importada a outfit reservada 1530 para a montaria Sanshou do Kankuro classico, usando a outfit Shippuden 1529 como referencia estrutural. A folha RGBA 384x1536 preserva layout 3x3, quatro direcoes e dois frame groups com 8 frames idle e 8 walk; foram acrescentados 512 sprites (276207-276718), e os dois grupos reexportados coincidiram pixel a pixel com a fonte. O E3 usa 1530 somente quando a outfit anterior e 37 e mantem 1529 para a versao Shippuden. A configuracao `async-outfit` residual da 1529 foi removida do catalogo canonico, alinhando-o aos clients. Fonte, manifesto e reexportacoes em `importados/sanshou-e3-kid-1530-20261009/`. Backup imutavel: `versions/20261009-003821-864113/`. Relatorios: `reports/import-sanshou-e3-kid-1530-20261009.json`, `reports/export-sanshou-e3-kid-1530-20261009.json`, `reports/validation-final-sanshou-e3-kid-1530-20261009.json` e `reports/sync-runtime-sanshou-e3-kid-1530-20261009.json`.

- 2026-10-09: Configurados os baus intermediarios do Passe de Batalha SID 25591-25595 / CID 24706-24710 para Water Aura, Kijin Aura e skins Kijin de Kurenai, Shino e Kimimaro. As descricoes informam desbloqueio permanente, confirmacao antes do consumo e livre negociacao; aparencias e propriedades DAT/OTB foram preservadas. O catalogo do passe continua exibindo as previas originais das auras/skins, mas entrega o respectivo bau. Validacao profunda e sincronizacao com servidor, RME, PC e mobile aprovadas em `reports/validation-final-battlepass-unlock-chests-20261009.json` e `reports/sync-runtime-battlepass-unlock-chests-20261009.json`.

- 2026-10-19: Convertidas as tres animacoes iniciais do E3 do Zabuza em efeitos independentes: Effect IDs 1474 (Kid), 1475 (Shippuden) e 1476 (Oni), cada um com 9 frames de 64x64 a 100 ms. O primeiro cast agora deixa o efeito no SQM original, inicia imediatamente a invisibilidade de cinco segundos e mantem Zabuza livre para se mover, sem trocar sua outfit nem aplicar self-snare; o recast e as outfits de impacto 1524/1526/1528 foram preservados. Foram acrescentados 108 sprites (276729-276836). Backup imutavel: `versions/20261019-155840-601070/`. Fontes efetivamente importadas e manifesto em `importados/zabuza-e3-vanish-effects-20261019/`. Relatorios: `reports/import-zabuza-e3-vanish-effects-20261019.json`, `reports/export-zabuza-e3-vanish-effects-final.json`, `reports/validation-zabuza-e3-vanish-effects-20261019.json` e `reports/sync-runtime-zabuza-e3-vanish-effects-20261019.json`.

- 2026-10-20: Corrigido o alinhamento das auras da outfit Zabuza Classico (ID 2183). Adicionado somente `aura-displacement: -7 -8` em `creatures.otml`, compensando o deslocamento cosmetico da skin e mantendo a ancora da aura no SQM. DAT, SPR, OTB e mapa permanecem byte a byte inalterados. Conferencia nativa com tres skins e tres auras; validacao profunda sem erros. Sincronizacao oficial com PC, mobile e NWO-STUDIO, hashes e tres RARs testados em `reports/sync-runtime-zabuza-aura-alignment-20261020.json`; metadados conferidos tambem no worktree `trello-resolve`. Relatorio: `reports/validation-zabuza-aura-alignment-20261020.json`.

- 2026-10-20: Corrigida a descricao da Kubikiribouchou Box (SID 24967 / CID 24082) para informar sua finalidade cosmetica de decoracao de house. Atualizados somente o texto no XML canonico, os tres indices correspondentes de data/generated/items.lua e a descricao da recompensa premium de nivel 23 no catalogo Kijin. Removida a referencia obsoleta a desbloqueio da vocacao Zabuza. DAT, SPR, OTB, mapa, precos e propriedades preservados. Testes do catalogo e do passe aprovados; validacao profunda e sincronizacao oficial com hashes e RARs testados em reports/validation-battlepass-cosmetic-box-20261020.json e reports/sync-runtime-battlepass-cosmetic-box-20261020.json.

- 2026-10-20: nomenclatura dos utensilios 2512/3412, 2556/3459 e 2569/3472 corrigida de Bronze para Cobre; receitas e clients PC/mobile alinhados, propriedades e binarios preservados. Validacao profunda e sincronizacao runtime aprovadas.

## 2026-10-20 - Colisao dos carvalhos (card kAYVbUBV)
- Itens 14573/13696 e 14574/13697: XML blocking=1 para impedir passagem. DAT/SPR/OTB/mapa preservados.
- Validacoes deep-spr antes/depois aprovadas; sync-runtime-oak-blocking-20261020.json aprovado, com hashes e arquivos compactados testados.

## 2026-10-20 - Colisao da bancada da forja (card 58AP68sF)
- Componentes 25215..25218 / 24330..24333: XML blocking=1, coerente com DAT/OTB. Demais atributos e binarios preservados.
- Deep-spr antes/depois aprovado; sync-runtime-forge-blocking-20261020.json aprovado, 30 destinos e compactados testados.


## 20/10/2026 - Preparacao da troca visual das aguas (card iypxbXLe)

- Importador do NWO-ASSETS ganhou preserve_layout=1: troca apenas referencias de pixels, preservando patterns, camadas, exactSize, tempos variaveis, loop, frame inicial e propriedades. Versionamento, verificacao de hashes/pixels e rollback permanecem obrigatorios.
- 28 testes aprovados, incluindo importacao completa em assets sinteticos com versao RAR testada e restauracao por falha simulada;67 folhas originais de agua preparadas em modo somente leitura. Inventario atualizado:71 candidatos ativos,67 superficies e24 variantes adicionais localizadas por referencias de sprites.
- DAT/SPR/OTB/XML/mapa oficiais permanecem intactos em relacao ao inicio desta analise. Validacao profunda sem erros ou avisos. Correcao visual ainda nao aplicada: aguarda aprovacao da paleta e conferencias finais antes da importacao/sincronizacao. Card permanece Em correcao; nenhum novo card movido para Validacao nesta etapa.
- Relatorio: trello-resolve/water_import_tooling_report.json; NWO-ASSETS/reports/validation-water-import-tooling-20261020.json. Sem alteracao de runtime PC/mobile; APK dispensado pelo usuario.

## 03/11/2026 - Promover assets consolidados para a branch principal

- DAT, SPR, items.otb e items.xml consolidados da mob-estrelado promovidos para master do NWO-ASSETS, main do client PC e main do servidor, sem transferir código de missões ou dos Estrelados.
- Preservados os 31.838 registros do DAT do pacote commitado anteriormente na main, incluindo pixels, propriedades e tempos das animações. Acrescentados 47 itens (Client IDs 26053-26099 / Server IDs 26938-26984). Os itens do evento 26934-26937 mantêm seus IDs; os quatro materiais antes conflitantes continuam em 26981-26984.
- Preservadas todas as definições existentes no XML da main, incluindo as lápides coloridas 14271-14381 e o texto atualizado dos guizos 25601. OTB mantém os vínculos, propriedades e SpriteHash dos itens antigos da main. Catálogo derivado do servidor atualizado com as entradas novas já preparadas.
- Validação profunda aprovada, versão compactada criada/testada antes da alteração e sincronização obrigatória concluída: 31 arquivos e três RARs, incluindo mobile, RME e NWO-STUDIO. O 860.rar foi recriado preservando o perfil OTFI da main. Verificação estática mobile aprovada; APK dispensado pelo usuário.
- Relatórios: reports/main-asset-pick-verified-20261103.json, reports/main-committed-dat-comparison-20261103.json, reports/validation-main-asset-pick-final-20261103.json, reports/sync-main-asset-pick-20261103.json e reports/version-before-main-asset-pick-20261103.json.

## 03/11/2026 - Aparência preparada para o Sai Fighter

- Importada a folha original lutador_iwa-Sheet como nova outfit2034, antes vazia e sem uso como outfit nos conteúdos consultados. Quatro direções, quadros64x64, oito quadros parado e oito de caminhada, com100ms por quadro. Preservados os pixels, sem redimensionamento ou geração por IA.
- NWO-ASSETS criou/testou a versão20261103-153203-173298 antes de modificar DAT/SPR. Foram acrescentados256sprites(296965–297220); demais outfits, registros DAT, sprites anteriores, OTB/XML de itens e mapa permaneceram preservados. A exportação da outfit reproduziu a folha original e confirmou os tempos dos dois grupos.
- Validação profunda e sincronização com PC, mobile, servidor, RME e NWO-STUDIO aprovadas. Originais e manifesto arquivados em NWO-ASSETS/importados/sai-fighter-2034-20261103. Relatórios sai-fighter-*.json em NWO-ASSETS/reports. A mudança é de assets; não houve alteração de código dos clients nem compilação de APK.
- A criação do monstro Sai Fighter aguarda o nível ou mob de referência que o usuário optou por definir. Nenhum atributo foi presumido; XML/registro/spawn do monstro ainda não foram criados. Sem banco, publicação, commit ou push nesta tarefa.


## 03/11/2026 - Sai Fighter criado no nível 400

- Concluído o monstro comum Sai Fighter, nível 400/tier 10, com a outfit 2034 já importada de lutador_iwa-Sheet. Criado data/monster/Iwagakure/Sai Fighter.xml e adicionado o registro em monsters.xml.
- A pedido do usuário, calculada uma base de balanceamento pelo fator 400/170 do Dirt Pugilist: 8.000 de vida, 1.334 de XP, dano corpo a corpo de 1.376 a 2.292 a cada 1.000 ms, armadura 3.388 e defesa 24. Velocidade 660 por extrapolação de Water Shinobi (300/610) e Water Assassin (320/620). Loot Bone (11574), de 1 a 9, com chance base preservada de 40%; corpse Loot bag (7342). Valores nominais sujeitos às taxas e modificadores do jogo.
- XML, cálculo, registro único, tier, vínculo de spell/evento e IDs de loot/corpse conferidos. O carregador XML real de C++ aceitou os atributos com ASAN/UBSAN; dependências de Game/Lua/itens simuladas, sem iniciar o servidor ou acessar banco. Cálculos e evidências em Server-Data-Nwo/data/docs/monsters/sai-fighter-balance-20261103.json; log em G:\Meu Drive\NEW NWO\logs\sai-fighter-native-loader-20261103.log.
- Mantida a validação profunda e sincronização de assets aprovadas na etapa anterior, incluindo desktop, mobile e NWO-STUDIO. Esta etapa alterou apenas o cadastro do monstro, sem novo código de client ou compilação de APK. Não foram alterados outros monstros, taxas globais, spawns ou mapa. Para QA, carregar os novos XMLs e usar /m Sai Fighter; validar animação, alcance, dificuldade e loot em jogo. Sem publicação, commit ou push nesta tarefa.


## 05/11/2026 — Mesa de Madeira Horizontal

- Ampliada deterministicamente a parte esquerda SID 19833 / CID 18948, complementando SID 19832 / CID 18947. Tampo visível passa de 47 para 64 pixels, cobrindo os dois SQMs. Pixels reutilizados sem suavização. Flags e elevação 10 preservadas.
- Importação versionada em 20261105-125351-307734, validada e sincronizada pelo fluxo oficial para PC main, mobile, servidor, RME e NWO-STUDIO. Manifesto e PNGs em importados/table-horizontal-main-20261105. Relatórios import-table-horizontal-main-20261105.json e sync-table-horizontal-main-20261105.json.

- 05/11/2026 — Salvo mapa 27 com 478 SQMs de acabamento a partir do mapa 26 autoral. Conferidos 2.286 SQMs modificados pelo usuário. Ajustadas faces congeladas, margens de gelo e transições entre neve e pedra. Retiradas três faces antigas sobre o novo maciço. Conservadas as cinco remoções manuais de pedra, os pisos, as 58 ausências e as propriedades físicas. Auditoria de tiles e metadados aprovada com validação profunda. Relatório NWO-ASSETS/reports/east27-final-20261105.json.

- 05/11/2026 — Mapa 28 salvo com 412 SQMs ajustados a partir do mapa 27 atual. Bordas comuns de 315 SQMs foram trocadas pelos perfis de pedra congelada da mesma forma. Faces do relevo no andar 2 também receberam o material congelado. Conferidos os 89 ajustes manuais, o encaixe das bordas, as propriedades físicas e os metadados. Validação profunda aprovada. Relatório NWO-ASSETS/reports/east28-final-20261105.json.


## 05/11/2026 — Importacao consolidada de itens e efeito

- Baseline consolidada com 34 itens novos nos Server IDs 27047–27080 e Client IDs 26162–26195, incluindo equipamentos e as 16 partes do portao de Iwagakure. Efeito de dragao de agua 1482 atualizado. Fontes, manifestos e exportacoes em importados/all-sprites-20261105.
- O pacote inclui tambem o ajuste da Mesa Horizontal SID19832/19833, com a parte esquerda CID18948 ampliada conforme o registro anterior. DAT, SPR, OTB e XML versionados como um conjunto coerente. Validacoes profundas e sincronizacao de runtime aprovadas, com 31 destinos conferidos por hash.
- Relatorios de importacao, exportacao, validacao e sincronizacao correspondentes foram incluidos no commit aa56a0346d. Backups imutaveis permanecem nas versions locais.

## 05/11/2026 — Outfit da bolha do E4 do Tobirama

- Reservada a Outfit ID 2012 para a bolha centralizada no Tobirama, usando como referencia estrutural a outfit 1027. A folha possui 320x320 pixels por direcao, quatro direcoes, nove frames de 100 ms e animacao continua.
- A aparencia foi derivada deterministicamente do efeito canonico 1478, sem redimensionamento, suavizacao ou geracao por IA. Importacao validada na versao imutavel 20261105-214909-892415; manifesto, folha importada e fonte de referencia arquivados em importados/tobirama-e4-bubble-outfit-2012-20261105. Validacao profunda e sincronizacao de runtime aprovadas nos relatorios validation-final-tobirama-e3-e4-20261105.json e sync-runtime-tobirama-e4-outfit-2012-20261105.json.

## 05/11/2026 — Correcao da outfit do primeiro recast do E4 do Tobirama

- A Outfit ID 2012 foi substituida pelos 10 frames canonicos do efeito 1479, com quadros de 320x320 pixels, quatro direcoes, 100 ms por frame e animacao continua. O campo original do E4 permanece usando os efeitos 1477 e 1478.
- A folha foi gerada deterministicamente sem alterar os pixels da fonte. Importacao validada na versao imutavel 20261105-231505-273405; manifesto, folha e fonte 1479 arquivados em importados/tobirama-e4-cut-outfit-2012-20261105. Validacao profunda e sincronizacao de runtime aprovadas nos relatorios validation-final-tobirama-e4-cut-outfit-fix-20261105.json e sync-runtime-tobirama-e4-cut-outfit-fix-20261105.json.

## 06/11/2026 - Impacto do M4 do Tobirama no efeito 291

- O arquivo effect_291_ possuia 192x3264 pixels, formado por dois patterns horizontais de 34 frames de 96x96. O pattern da direita foi removido e o da esquerda foi preservado integralmente, sem redimensionamento, suavizacao ou alteracao de pixels.
- O efeito 291 foi substituido pela sequencia resultante de 96x3264, com 34 frames de 100 ms, pattern unico e sem loop. O M4 do Tobirama manteve o missile 84 e passou a usar o efeito 291 no impacto.
- A importacao criou a versao imutavel 20261106-015940-817420. Fonte original, PNG importado e manifesto foram arquivados em importados/tobirama-m4-effect291-left-20261106.
- Validacao profunda e sincronizacao com desktop, mobile e NWO-STUDIO aprovadas nos relatorios validation-final-effect-291-left-tobirama-m4-20261106.json e sync-runtime-effect-291-left-tobirama-m4-20261106.json.

## 06/11/2026 - Novos impactos do M3 e M4 do Tobirama

- O efeito 291 do impacto do M4 foi substituido pela folha `effect_291_-sheet.png`, com 15 frames de 96x96 a 100 ms, pattern unico e sem loop.
- A folha `aguinha_54_-sheet.png` foi importada no Effect ID 2066, antes vazio e sem referencias, com 10 frames de 96x96 a 100 ms. Somente o M3 do Tobirama passou a usar esse novo ID; o efeito 2462 foi preservado para os outros personagens.
- Os efeitos 291 e 2066 receberam `effect-displacement: 16 0`, deslocando a renderizacao 16 pixels para a direita. Importacao validada na versao imutavel `20261106-034813-951535`, com 132 novos sprites (306153-306284).
- Fontes e manifesto arquivados em `importados/tobirama-m3-m4-impact-remakes-20261106/`. Relatorios: `reports/import-tobirama-m3-m4-impact-remakes-20261106.json`, `reports/export-tobirama-m3-m4-impact-after-remakes-20261106.json`, `reports/validation-final-tobirama-m3-m4-impact-remakes-20261106.json` e `reports/sync-runtime-tobirama-m3-m4-impact-remakes-20261106.json`.

## 06/11/2026 - Protecao visual do recast do E4 do Tobirama

- A outfit 2012 do primeiro recast recebeu `async-outfit` e `hidecreatureinfo`, seguindo o comportamento da outfit 2186 do E4 do Zabuza. Durante seus 1000 ms, nome, barras e aura deixam de ser renderizados.
- Os metadados canonicos foram sincronizados com desktop, mobile e NWO-STUDIO sem alterar DAT, SPR, OTB ou mapa. Validacao profunda e sincronizacao aprovadas em `reports/validation-tobirama-e4-paper-bomb-20261106.json` e `reports/sync-runtime-tobirama-e4-paper-bomb-20261106.json`.

## 07/11/2026 — Baú portátil e pergaminhos definitivos das missões

- Tesouro Amaldiçoado: criado SID 27081/CID 26196, contíguo aos máximos anteriores, por `import-cloned-items`. Referência portátil SID 26969/CID 26084; aparência exportada sem edição do CID 24091/SID 24976, 32×32 RGBA. Propriedades DAT/OTB clonadas e registros anteriores preservados. Nome e descrição próprios no XML. Versão testada `20261107-032006-836302`; relatório `reports/import-cursed-inventory-chest-20261107.json`.
- Mayu: substituídas somente as aparências de SID/CID 26976/26091, 26977/26092 e 26978/26093. Associação expressamente aprovada: `pergaminhos-verde.png` Roubado, `pergaminhos-roxo.png` Renovado e `pergaminhos-cobre.png` Restaurado. PNGs RGBA originais de 32×800, com 25 quadros de 32×32 e duração de 100 ms; sem recorte, redimensionamento ou alteração de pixels. Preservadas propriedades; importador atualizou animação e SpriteHash. Versão testada `20261107-033617-976946`; relatório `reports/import-mayu-scrolls-20261107.json`.
- Conferidos os 75 quadros exportados contra os PNGs originais, byte a byte nos pixels. Nomes e descrições XML das três formas atualizados; `papel-mofado.png` não foi utilizado. Baú decorativo e mapa binário preservados. Atualizada apenas a referência de retorno de Emiko em `assets/world/routes.xml` para 1209,785,6, espelhada no XML do servidor.
- Validação final profunda sem erros em `reports/validation-development-final-20261107.json`. Sincronização transacional aprovada em `reports/sync-runtime-development-feedback-20261107.json`: 31 arquivos, hashes conferidos, par OTB/XML no servidor/RME/NWO-STUDIO, DAT/SPR nos dois clients e NWO-STUDIO, cinco OTMLs e arquivos compactados testados.
- Entradas e manifestos validados arquivados em `importados/cursed-inventory-chest-20261107/` e `importados/mayu-scrolls-20261107/`. Alterações locais anteriores e versões antigas foram preservadas.

- 08/11/2026 — Consolidado em `NWO-ASSETS/GUIA-DE-MAPEAMENTO.md` o guia de construção e acabamento de mapas, com regras para caminhos, bordas, transições entre andares e validação das revisões.


## 08/11/2026 — Muralha Iwa: conjunto de oito itens e mapa canônico do servidor

- Adicionados oito itens novos, Server IDs 27082–27089 / Client IDs 26197–26204. Origens: 25562, 25563, 25564, 25565, 25566, 25567, 25568 e 26797 (o último print é 26797, não 26977; o pergaminho 26977 permaneceu intacto).
- Preservados os três PNGs fornecidos e completadas as peças 25564, 25566, 25567, 25568 e 26797 com recolor por paleta exata de 11 cores. Transparência, contornos e pixels mantidos nas exportações recoloridas; o canto recebido foi importado como fornecido. Horizontal/vertical conservam suas três variações, sem achatamento de patterns. Novos Sprite IDs 306361–306400; propriedades DAT/OTB e conteúdo antigo preservados.
- Versão dos itens `20261108-040746-696599` criada/testada antes da gravação. Manifesto, PNGs fornecidos, recolors e originais exportados arquivados em `NWO-ASSETS/importados/muralha-iwa-20261108/`, com tabela de IDs no README. Prévia reexportada em `NWO-ASSETS/work/muralha-iwa-recolor-20261108/novos-itens-conferencia.png`.
- O usuário designou o mapa atual da pasta world do servidor como a nova baseline. O OTBM e seu ZIP são equivalentes, SHA-256 `0e6b4ec99c87f8ddb3000cec35581df9eec3a15fa2c26a59354d6b6f37f08390`. Adotado com o publicador versionado do NWO-ASSETS, mantendo o mapa recebido byte a byte e todos os assets fora do mapa intactos; versão `20261108-042035-174171`. A primeira tentativa foi bloqueada por um backend do Map Studio ainda aberto; o mapa permaneceu intacto. Após o usuário confirmar o fechamento, foi encerrado somente esse backend ocioso para liberar o arquivo; nova versão e publicação concluídas.
- Sincronização obrigatória concluída com servidor, RME, PC, mobile e NWO-STUDIO, incluindo metadados e mapa nos destinos previstos. Hashes conferidos e RARs 860/1098/mapanovo testados; arquivo 1098.rar equivalente ao 860.rar. Validação profunda sem erros ou avisos, oito PNGs reexportados pixel a pixel e verificação estática mobile aprovadas.
- Relatórios em `NWO-ASSETS/reports/`, evidências em `G:/Meu Drive/NEW NWO/logs/muralha-iwa-recolor-20261108/`. Sem banco, APK (dispensa anterior mantida), build de executável ou publicação remota. Alterações nas branches mob-estrelado, sem commit/push automático.


## 08/11/2026 — Quatro novos encaixes dos canos de metal

- Comparados os dez PNGs de `NWO-ASSETS/sprites/canos` com os itens estáticos do catálogo canônico por pixels RGBA. Importadas somente quatro peças diferentes: `12.png`, `34.png`, `peca restante12.png` e `peca22.png`, com Server IDs 27090–27093 e Client IDs 26205–26208. Nenhum cano antigo foi substituído.
- Ignorados seis duplicados: `1.png` (27027), `2.png` (27028), `3.png` (27029), `peca2.png` (27030), `peca restante1.png` (27031) e `modelo feio mas que pode ser usado.png` (27032). O último tem 64×63; acrescentar uma linha transparente apenas para comparação prova a igualdade com o 27032, sem editar/importar o original.
- As peças novas mantêm as propriedades e dimensões das referências 27027, 27029, 27031 e 27030. PNGs fornecidos preservados; cópias exportadas do DAT/SPR confirmadas pixel a pixel. Versão completa `20261108-043809-791533` criada e testada antes da gravação; sprites novos [306401, 306424].
- Sincronização obrigatória concluída com servidor, RME, client PC, mobile e NWO-STUDIO. Hashes dos destinos conferidos e RARs testados. Mapa canônico do servidor mantido byte a byte, assim como OTFI/OTML e os itens antigos. Validação profunda sem erros/avisos e verificação estática mobile aprovadas.
- Fontes, manifesto e tabela de IDs arquivados em `NWO-ASSETS/importados/canos-novos-20261108/`. Prévia em `NWO-ASSETS/work/canos-novos-20261108/canos-novos-conferencia.png`; relatórios em `NWO-ASSETS/reports/` e evidências em `G:/Meu Drive/NEW NWO/logs/canos-novos-20261108/`. Alterações nas branches mob-estrelado; sem banco, build APK (dispensa mantida), teste in-game, commit ou push nesta tarefa.


## 08/11/2026 — Kakashi Shippuden e peças do telhado de Iwagakure

- Atualizada a aparência do Kakashi Shippuden na outfit 335 com `kakashi-Sheet.png`. Preservados o cadastro da skin, suas propriedades, quatro direções e dois grupos de oito frames, com os tempos já existentes: 100 ms no primeiro grupo e 125 ms no segundo. A folha completa reexportada coincide pixel a pixel com a recebida.
- Substituídas somente as aparências dos itens 27067–27072 (Client IDs 26182–26187), preservando propriedades DAT/OTB/XML e layout estático 64×64. As associações foram escolhidas pela correspondência das partes visuais existentes, registradas no manifesto e no README arquivado.
- Adicionada a peça excedente `portão iwagakure2.png` como item novo 27094 / Client ID 26209, clonando as propriedades do 27072. Os demais itens do portão, canos, muralhas e demais registros DAT permaneceram intactos. Mapa, OTFI e cinco OTML preservados byte a byte.
- Três versões completas criadas e testadas antes das respectivas gravações: 20261108-045001-361290, 20261108-045128-542484, 20261108-045223-174067. Reexportação dos sete itens e da outfit, conferência dos pixels, validação profunda sem erros/avisos e sincronização obrigatória com servidor, RME, PC, mobile e NWO-STUDIO aprovadas; hashes e RARs conferidos. Verificação estática mobile aprovada, sem APK pela dispensa do usuário e sem teste in-game nesta tarefa.
- PNGs originais, manifestos e tabelas arquivados em `NWO-ASSETS/importados/telhado-iwagakure-20261108/` e `NWO-ASSETS/importados/kakashi-shippuden-20261108/`. Prévias em `NWO-ASSETS/work/kakashi-telhado-20261108/`; relatórios em `NWO-ASSETS/reports/` e evidências em `G:/Meu Drive/NEW NWO/logs/kakashi-telhado-20261108/`. Alterações nas branches mob-estrelado, sem banco, commit ou push automático.

## 12/11/2026 - Chave Amaldiçoada e Relíquia Antiga

Substituição visual da Relíquia Antiga SID 26969 / CID 26084 pela referência Green Crystal SID 11464 / CID 10580, e da Chave Amaldiçoada SID 26963 / CID 26078 pela Silver key SID 2088 / CID 2969, confirmada pelo usuário. PNGs RGBA de 32×32, estáticos, uma camada/padrão/frame. A operação preservou propriedades DAT/OTB e atualizou aparência e SpriteHash. Pixels dos dois destinos conferidos contra as referências exportadas.

Versões 20261112-053120-069201, 20261112-053334-550711. Relatórios import-kino-reliquia-20261112.json, import-pescador-chave-20261112.json e sync-mission-comments-20261112.json aprovados. Validação profunda sem erros e sincronização oficial completa, com 34 destinos conferidos por SHA-256 e três RARs testados. Mapa oficial preservado. Entradas e manifestos arquivados em importados/mission-comments-20261112/.

## 14/11/2026 - Promoção dos assets da mob-estrelado para a principal

- Promovidos para `master` do NWO-ASSETS, `main` do servidor e `main` do client PC somente os assets finais da `mob-estrelado`: `Tibia.dat`, `Tibia.spr`, `items.otb`, `items.xml` e `860.rar`. Código funcional de missões/hunts e DLLs da branch não foram incluídos.
- A baseline da principal coincide com os pais dos commits selecionados; os cherry-picks foram aplicados sem conflito e os blobs finais conferidos como idênticos aos da `mob-estrelado`. DAT final com Client ID máximo 26615, SPR com 313.746 sprites e OTB com Server ID máximo 27500.
- Versão imutável anterior à promoção `20261114-042046-453544` criada e testada com o mapa oficial; alinhamento final versionado em `20261114-042212-985240`. Validação profunda concluída sem erros ou avisos.
- Sincronização oficial aprovada para servidor, RME-NARUTO, client PC, mobile e NWO-STUDIO: 34 destinos conferidos por SHA-256 e os arquivos RAR testados. Relatórios `align-server-world-main-after-mob-estrelado-promotion-20261114.json`, `validation-main-promotion-final-20261114.json` e `sync-runtime-main-promotion-20261114.json` em `reports/`.

## 14/11/2026 - Guizos de novembro

- Criados os itens Kakashi's Guizos de novembro, Server IDs 27501–27502 / Client IDs 26616–26617, clonando propriedades e pixels dos Guizos 25601–25602. Aparências estáticas 32×32, sem alteração dos registros anteriores.
- O item ativo descreve o período de 20/11/2026 às 10h até 25/11/2026 às 23h59. O evento entrega quatro Guizos vinculados por personagem; cada Guizo concede uma hora de Double XP após confirmação.
- Versão imutável `20261114-043731-108910` criada e testada antes da gravação. Importação, validação profunda e sincronização de 34 destinos aprovadas; DAT final até Client ID 26617, SPR com 313.748 sprites e OTB até Server ID 27502.
- Fontes exportadas e manifesto arquivados em `importados/november-guizos-20261114/`. Relatórios `import-november-guizos-20261114.json`, `validation-november-guizos-final-20261114.json` e `sync-runtime-november-guizos-20261114.json` preservados em `reports/`.


## 16/11/2026 - Visuais das missões de Mayu e Fuudo

- Substituída a aparência do pergaminho completo de Predator, SID 27098 e CID 26213, pelo pergaminho roxo de referência CID 26092.
- Substituídas as aparências do Frasco de Coleta, SID 26970 e CID 26085, e da Amostra Contaminada, SID 26971 e CID 26086, pelas referências CID 26159 e CID 26160.
- Importação com 25 frames de 100 ms no pergaminho, propriedades dos destinos preservadas pelo programa, versão imutável testada, pixels e SpriteHash conferidos. Relatórios import-mission-feedback-20261116.json, validation-final-mission-feedback-20261116.json e sync-runtime-mission-feedback-20261116.json em reports.
- A seleção de OTFI e OTB no validador passa a usar os caminhos canônicos de assets. As cópias de análise em work deixam de interferir na seleção. Testes cobrem a presença de backups e a ausência de arquivo canônico.


## 16/11/2026 - Itens e outfits recebidos em sprites

- Auditados 60 PNGs com comparação de pixels contra as aparências completas do DAT/SPR e as imagens arquivadas. As 42 paredes e pontes correspondem aos SIDs 26985–27026, CIDs 26100–26141. skill_tubarao-Sheet.png corresponde ao efeito 1481.
- Criados dez itens nos SIDs 27503–27512 e CIDs 26618–26627 pelo fluxo import-cloned-items. Referência SID/CID 5881 para propriedades de material empilhável, móvel e carregável, com peso de 0,8 oz. Os nomes seguem os arquivos PNG recebidos. A atualização dos nomes conferiu byte a byte o XML dos itens anteriores.
- Preenchidas as outfits vazias 1539–1545 em ordem com abelha, abelha boss, basilisk boss, minerador boss, mulher da hunt de abelha, homem da hunt de abelha e samurai de Iwa. Referências 2127 para quadros 64×64 e 631 para a abelha boss de 96×96. Todas usam quatro direções, dois grupos de oito frames e duração de 100 ms. A busca de referências conferiu os cadastros de NPCs, monstros, vocações, spells e código dos clients.
- Versões imutáveis testadas 20261116-223835-433693 e 20261116-223934-626881. Acrescentados 1970 Sprite IDs, 313776–315745. Conferência de reexportação aprovada para os dez itens e as sete folhas completas de outfits.
- Validação profunda final e sync-runtime aprovados, com 31 cópias conferidas e três RARs testados. Fontes e manifestos em importados/sprites-batch-20261116. Relatórios, inventário de duplicatas e lista CSV de IDs em reports/*sprites*-20261116.*.


## 17/11/2026 - Consolidação dos emojis e modelos 3D da main

- Incorporados os 67 efeitos 3378–3444 exportados do pacote 860.rar da main 793c4401 do client. As folhas originais têm 48 frames de 96×96, 50 ms por frame, ciclo único e deslocamento DAT 24×24. Pixels, propriedades, layout e metadados de animação foram comparados com a origem.
- Acrescentado Tibia.glb ao conjunto canônico e à sincronização oficial de PC, mobile e NWO-STUDIO. O fluxo verifica hashes, arquivos compactados e restauração de destinos em caso de falha.
- O importador de efeitos aceita acréscimo explícito com IDs contíguos e dry-run. A ferramenta permite preservar e editar o número de ciclos de animação. Testes cobrem append, lacunas, preservação de outras categorias, ciclos e rollback do pacote de modelos.
- Preservados por comparação de pixels os dez materiais 27503–27512 e as sete outfits 1539–1545. As correções visuais de Mayu/Fuudo e as propriedades atuais dos tapetes foram mantidas. O mapa oficial do servidor e a cópia operacional foram conferidos por SHA-256.
- Importação, ajuste de ciclos, versões imutáveis testadas, validação profunda e sync-runtime final aprovados. Fontes e manifestos arquivados em importados/main-emojis-20261117. Relatórios em reports/*main*20261117*.json.
- Os 112 testes com fixtures passaram. Os quatro testes históricos de test_local_baseline fixam uma baseline antiga e já divergiam dos arquivos presentes antes desta integração.


## 17/11/2026 - Quinas de telhado de Iwagakure

- Adicionados 120 itens estáticos de telhado nos Server IDs 27594–27713 e Client IDs 26709–26828, totalizando 480 Sprite IDs novos (327411–327890).
- Importadas as peças das paletas base padronizada, arenito dourado, areia palha, ocre queimado, terracota, oliva seco, cinza quente e os quatro complementos originais de savana.
- As peças 10–17 e os pisos clonam individualmente as propriedades dos SIDs 26925–26933 e 27046. As quinas adicionais e suas variações de pedra usam as referências equivalentes de piso ou sobreposição conforme a geometria.
- Versão imutável `20261117-224047-133520` criada e testada antes da gravação. Dry-run, importação, conferência de pixels 120/120, validação profunda e sincronização oficial foram aprovados.
- Manifesto, PNGs originais e reexportações de conferência arquivados em `importados/quinas-telhado-iwagakure-20261117/`. Relatórios preservados em `reports/*quinas-telhado-iwagakure*20261117*.json`.


## 18/11/2026 - Remakes de Dirt Pugilist e Dirt Samurai

Substituída a aparência da outfit 2131 de Dirt Pugilist por guerreiro_doton_maromba_-Sheet.png e da outfit 2127 de Dirt Samurai por soldado_doton.png. Cada outfit conserva duas frame groups de oito frames, quatro direções e duração de 100 ms por frame. A importação confirmou os pixels e as propriedades DAT, com versão testada 20261118-153125-362954.

Sincronização oficial concluída para servidor, PC, mobile, RME-NARUTO e NWO-STUDIO, com hashes de 37 destinos conferidos e três RARs testados. Entradas arquivadas em importados/iwagakure-mob-remakes-20261118. Relatórios em reports/*iwagakure*20261118.json.


## 18/11/2026 - Cinco novas outfits Doton

Importadas as outfits 1546 (guerreiro_doton_maromba_variacao-Sheet.png), 1547 (monk_doton-Sheet.png), 1548 (shinobi_de_iwagakure-Sheet.png), 1549 (shinobi_de_iwagakure_2-Sheet.png) e 1550 (soldado_doton_2-Sheet.png). A faixa livre começa em 1546 porque a outfit 1545 identifica Iwa Samurai.

Usado o layout da outfit 2034, com quatro direções, duas frame groups de oito frames de 64x64 e 100 ms por frame. Os dois PNGs de Shinobi tinham 257 pixels de largura. As cópias de importação receberam o recorte de uma coluna direita totalmente transparente e os originais foram arquivados.

Versão testada 20261118-153633-125121. Pixels, propriedades, registros DAT não alvo, payload SPR anterior e mapa validados. Sincronização oficial aprovada com 37 destinos conferidos por hash e três RARs testados. Entradas e manifesto em importados/iwagakure-mob-remakes-20261118. O arquivo skill_tubarao-Sheet.png corresponde visualmente ao efeito 1481 já existente.


## 19/11/2026 - Nomes dos itens de loot de Iwagakure

Renomeado o Server ID 7429 para Stonewalker Shoes, preservando todos os atributos existentes. Nomeados os IDs já presentes no OTB/DAT: 24310 (Client ID 23425), Granite Shuriken; 14526 (Client ID 13649), Iwa Vest; 7453 (Client ID 7453), Prospector Pants. Alteração exclusiva dos nomes em assets/items/items.xml, sem mudança visual ou de propriedades DAT/OTB.

Baseline e validação final profundas aprovadas, versão imutável 20261119-031311-278711 e sync-runtime concluído com 37 destinos conferidos por SHA-256 e três RARs testados. DAT, SPR, OTB e mapa preservados. Relatórios reports/iwagakure-item-names-20261119.json, reports/validation-final-iwagakure-names-20261119.json e reports/sync-runtime-iwagakure-names-20261119.json.


## 19/11/2026 - Novas outfits de Alma Afogada Quest, Bikochu e Scarab 2

Preenchidos os slots reservados 1551 (Alma Afogada Quest), 1552 (Bikochu) e 1553 (Scarab 2), sem substituir aparências existentes. PNGs originais RGBA de 256 × 1024, quatro direções, dois grupos de oito frames de 64 × 64 e 100 ms por frame; layout de referência 2034. A comparação com 524 outfits compatíveis e a busca nos conteúdos ativos não encontraram duplicatas nem uso prévio dos IDs.

Versão testada 20261119-033455-751195. Acrescentados 704 sprites; registros DAT não alvo, payloads SPR antigos, OTB, itens, metadados e mapa preservados. Pixels reexportados, validação profunda e sincronização de 37 destinos aprovados, com três RARs testados. Fontes e manifesto arquivados em importados/mob-outfits-alma-bikochu-scarab-20261119/. Relatórios em reports/*mob-outfits-alma-bikochu-scarab-20261119.json.


## 19/11/2026 - Lote aplicado dos remakes de itens

Substituídos os visuais dos Client IDs 2829 (Server 1963, Blue book), 2831 (1965, Green book) e 5090 (5091, Treasure map), mantendo as propriedades. Novos itens contíguos 27714/26829 (Calça Roxa, referência 27039), 27715/26830 (Lança-dardos carregado) e 27716/26831 (Lança-dardos vazio), ambos addons com referência 17368. Vazio configurado no XML com duration=2 e decayTo=27715.

Versões testadas 20261119-035449-366153 e 20261119-035707-160340. Dry-run, pixels reexportados, validação profunda e sync-runtime de 37 destinos aprovados, com mapa preservado e três RARs testados. Fontes e manifestos dos seis arquivos aplicados em importados/remakes-items-20261119/.

Pendentes de escolha: os remakes já existentes nos itens 27033–27036 e a calça marrom do 27038, que foi cadastrada como estátua. Comparados 17.300 registros de itens de layout compatível; cinco PNGs já tinham aparência idêntica na baseline. Arquivos pendentes permanecem em sprites/.


## 19/11/2026 - Remakes aplicados aos quatro IDs originais

Substituição visual nos Server/Client IDs 7417, 7422, 7424 e 7425 após confirmar que ainda eram antigos. Propriedades DAT/OTB e XML preservados. Os remakes já cadastrados nos IDs 27033–27036 permaneceram idênticos; o 27038 foi ignorado conforme escolha do usuário, mantendo aparência e propriedades.

Versão testada 20261119-040641-156762. Pixels reexportados iguais aos PNGs, registros protegidos e mapa inalterados, validação profunda e sincronização de 37 destinos aprovadas, com três RARs testados. Os quatro originais e o manifesto foram acrescentados a importados/remakes-items-20261119/. Lote concluído: sete substituições, três itens novos e um PNG já existente ignorado; sem decisões pendentes. Conclusão em reports/completion-remakes-batch-20261119.json.


## 19/11/2026 - Onze PNGs de itens restantes

Onze substituições visuais em Server IDs 26972, 11565, 7453, 26973, 5902, 26971, 26975, 26956 e 26965–26967; criado o item Bolsa do Minerador 27717/26832 por import-cloned-items com referência 5881. Apenas o skill_tubarao foi ignorado e permanece em sprites/. A fonte do Fragmento II foi repetida no III, por escolha do usuário; a âncora reutiliza seu PNG em dois frames de 100 ms, sem suavização ou redimensionamento.

Dry-run do item novo, pixels, propriedades, 32.673 registros DAT não alvo, mapa, validação profunda e sincronização de 37 destinos aprovados, com três RARs testados. Versões testadas: 20261119-041701-544008, 20261119-041941-525181, 20261119-042115-864600. Fontes e manifestos em importados/remaining-items-20261119/. Relatório reports/completion-remaining-items-20261119.json.

## 19/11/2026 - Mapa oficial atualizado para publicação

Incorporado à cópia operacional o mapa oficial de Server-Data-Nwo/data/world/mapanovo.otbm, SHA-256 7964590841823c00cb6eaaea236b5e97efc05dbd18a4947873a00fb9946283c5, com ZIP do servidor conferido. O arquivo oficial foi preservado; a adoção usou o publicador do NWO-ASSETS, com versão imutável testada 20261119-062335-927014, auditoria e validação profunda. DAT, SPR, OTB e XML de itens permaneceram iguais aos lotes de sprites já validados.

Relatório reports/adopt-current-server-map-20261119.json. Sincronização dos clients e editores registrada em reports/sync-runtime-items-map-commit-20261119.json.

## 20/11/2026 - Amostra Contaminada das missões

Substituída somente a aparência do SID 26971/CID 26086 pela referência SID 27045/CID 26160 confirmada pelo usuário. PNG RGBA 32x32 estático; Sprite ID 330425 acrescentado, propriedades e registros não alvo preservados. Importação, conferência de pixels, validação profunda e sincronização runtime aprovadas. Fontes/manifesto arquivados em importados/mission-visuals-20261120. Mapa operacional alinhado ao oficial data/world do servidor pelo fluxo com versão e auditoria, sem alterar o oficial. Relatórios import-mission-visuals-20261120.json e sync-runtime-mission-visuals-20261120.json (37 destinos, três RARs testados).

## 20/11/2026 - Portas privadas da Chiyo

Retiradas dez portas compartilhadas na área x2712-2766/y856-896/z8, substituídas durante a missão por portas privadas SID 1209/CID 1628. As nove posições do card e a porta adicional 2754,886,8 do caminho obrigatório conservam pisos, flags e todos os demais bytes. O mapa oficial recebido durante a tarefa foi preservado como nova origem (f4729e973198b4e4e96a923c0515a82d0763f0d8fb67ed8375291c0a2ca95c4f). Resultado 67cf99277e280070d733808caeb6035f795405640059218c83e00a91047a93b5; versões testadas 20261120-053618-111089 e 20261120-054740-503688.

Fluxo dirigido ampliado com `item_removals`: remoções exatas de nós simples, com auditoria que rejeita alterações de flags, atributos ou outros objetos. Sincronização aceita `expected_server_map_hash` para impedir sobrescrita de uma atualização externa durante a preparação. Vinte e um testes da ferramenta aprovados, incluindo proteção de tiles e sincronização; validações profundas aprovadas e 37 destinos/3 RARs conferidos. O ZIP do servidor foi recriado/testado pelo arquivador do NWO-ASSETS. DAT, SPR, OTB e XML de itens permanecem preservados nesta alteração de mapa.

## 26/11/2026 - Pisos recoloridos

Adicionados dois itens estáticos 32x32 clonando integralmente as propriedades DAT/OTB do piso SID 7348/CID 7348: `Piso Recolor com Luz e Sombra Atenuados` no SID 27755/CID 26870 e `Piso Recolor sem Luz e Sombra Atenuados` no SID 27756/CID 26871. Acrescentados os Sprite IDs 330579–330580.

Versão imutável testada `20261126-181544-018082`. Dry-run, pixels reexportados, registros antigos, mapa, validação profunda e sincronização de 37 destinos aprovados. Fontes, manifesto e reexportações arquivados em `importados/piso-recolor-20261126/`; relatórios preservados em `reports/*piso-recolor*20261126*.json`.

## 27/11/2026 - Substituição das palmeiras 2725 e 2726

Substituída somente a aparência do SID 2726/CID 3640 por `palmeira_01_64x64.png` e do SID 2725/CID 3639 por `palmeira_02_64x64.png`. Os dois itens permanecem estáticos em 64x64, com propriedades DAT/OTB preservadas. Acrescentados os Sprite IDs 330581–330588.

Versão imutável testada `20261127-164228-165926`. Pixels visíveis, transparência, registros não alvo, mapa e validação profunda foram aprovados; a sincronização oficial concluiu 37 cópias para servidor, PC, mobile, RME-NARUTO e NWO-STUDIO. Fontes, manifesto e reexportações arquivados em `importados/palmeiras-2725-2726-20261127/`; relatórios preservados em `reports/*palmeiras-2725-2726*20261127*.json`.

## 27/11/2026 - Outfits 1551–1553 normalizadas

Removidos de `creatures.otml` os blocos antigos de animação `Naruto JS` que ainda ocupavam as outfits 1551 (Alma Afogada Quest), 1552 (Bikochu) e 1553 (Scarab 2). Foram eliminados `async-outfit`, `hidecreatureinfo`, `linked-outfit` e os deslocamentos herdados, permitindo que as três aparências se comportem como outfits normais. Os registros 1554 e 1555 foram preservados.

DAT, SPR, OTB, XML de itens e mapa permaneceram inalterados. Validação profunda e sincronização oficial aprovadas, com 37 destinos conferidos e catálogos idênticos no PC, mobile e NWO-STUDIO. Relatórios preservados em `reports/*normal-outfits-1551-1553*20261127*.json`.

## 27/11/2026 - Sete outfits estáticas de NPCs

Preenchidos os slots reservados 1556 (Apicultor Chefe), 1557 (Apicultores), 1558 (Cidadão Pofado Direita), 1559 (Cidadão Pofado Front), 1560 (Daigo Ishikawa), 1561 (Genzo Ishikawa) e 1562 (Renji). Os PNGs originais RGBA de 64x64 foram repetidos deterministicamente nas quatro direções, sem redimensionamento ou alteração de pixels, usando a outfit estática 1514 como referência estrutural.

Cada outfit possui um grupo e um frame, sem `async-outfit`, `hidecreatureinfo`, `linked-outfit` ou qualquer entrada em `creatures.otml`. Versão imutável testada `20261127-203903-227241`; acrescentados 104 Sprite IDs no intervalo 330589–330692. Reexportações, validação profunda e sincronização oficial de 37 destinos aprovadas. Fontes, folhas efetivamente importadas, manifesto e reexportações arquivados em `importados/static-npc-outfits-1556-1562-20261127/`.

## 27/11/2026 - Outfits de Iwagakure, abelhas e personagens 01–03

Preenchidos 22 slots reservados contíguos: 1563 (Boss Shinobi Iwagakure), 1564 (Cidadão Andando), 1565 (Larva Abelha), 1566 (Mini Boss da Hunt de Abelha), 1567–1572 (Personagem 01 nas paletas Carmim, Oliva, Azul Petróleo, Violeta, Areia e Cinza Gelo), 1573–1578 (Personagem 02 nas mesmas paletas) e 1579–1584 (Personagem 03 nas mesmas paletas).

Todas usam a estrutura da outfit 2034: quatro direções, dois grupos de oito frames de 64x64 e 100 ms por frame, sem entradas ou flags em `creatures.otml`. O Boss Shinobi teve removida somente uma coluna direita totalmente transparente; a Larva recebeu duas colunas transparentes à direita para completar 256 px. Nenhum pixel visível foi redimensionado ou alterado.

Versão imutável testada `20261127-212355-119682`; acrescentados 5.440 Sprite IDs no intervalo 330693–336132. As 22 folhas não duplicam as 518 outfits compatíveis existentes. Reexportações, validação profunda e sincronização de 37 destinos aprovadas. Fontes, folhas efetivamente importadas, manifesto e reexportações arquivados em `importados/iwa-bee-character-outfits-1563-1584-20261127/`.

## 27/11/2026 - Itens apícolas, pílulas, selos, talismãs e fendas magmáticas

Substituídas 22 aparências existentes nos Server IDs 11469–11490: sete itens estáticos e quinze itens animados, preservando as propriedades DAT/OTB existentes. A ferramenta apícola aprimorada usa quatro frames, com 300 ms no primeiro e 100 ms nos demais; todas as outras animações usam 100 ms por frame.

Criados oito itens novos de fendas magmáticas nos Server IDs 27757–27764 e Client IDs 26872–26879, clonando as propriedades do SID 25871/CID 24986. As quatro versões sem bafo são estáticas em 96x96; as quatro com bafo possuem dez frames de 96x96. Foram preservadas as propriedades de bloqueio sólido, bloqueio de pathfinding e ordenação visual da referência, mantendo a flag de animação somente nas versões animadas.

Versões imutáveis testadas `20261127-225636-213968`, `20261127-225922-852813`, `20261127-230031-264084`, `20261127-230312-649788` e `20261127-230429-117655`. Acrescentados 656 Sprite IDs no intervalo 336133–336788. Os 30 PNGs reexportados conservaram exatamente transparência e pixels visíveis; dois arquivos tiveram apenas RGB invisível sob alpha zero normalizado. Validação profunda e sincronização oficial aprovadas. Fontes, manifestos e reexportações arquivados em `importados/items-sprites-20261127/`.

## 27/11/2026 - Kankuro Kid / Kankuro Clássico

Substituída somente a aparência da Outfit ID 37, usada pelo Kankuro Clássico/Kid. A folha `kankuro_kid-Sheet.png` corresponde exatamente à estrutura existente: 256x1024, dois grupos de oito frames, quatro direções e frames de 64x64. Grupos, durações, flags e referências da vocação foram preservados.

Versão imutável testada `20261127-232956-819185`; acrescentados 256 Sprite IDs no intervalo 336789–337044. A reexportação dos dois grupos recomposta em uma única folha permaneceu pixel a pixel idêntica ao PNG original, incluindo transparência. Validação profunda e sincronização de 37 destinos aprovadas. Fonte, manifesto e exportações anterior/posterior arquivados em `importados/kankuro-kid-37-20261127/`.

## 28/11/2026 - Cortinas invertidas em seis cores

Criados 12 itens estáticos novos nos Server IDs 27765–27776 e Client IDs 26880–26891. Os seis itens horizontais em 64x32 clonam, respectivamente, as propriedades dos SIDs 20489, 20491, 20493, 20495, 20497 e 20499; os seis itens verticais em 32x64 clonam as propriedades dos SIDs 20503, 20505, 20507, 20509, 20511 e 20513. As variações são roxo, vermelho, marrom, verde, preto e cinza, preservando exatamente a geometria e a transparência dos modelos aprovados.

Versão imutável testada `20261128-012617-934444`; acrescentados 24 Sprite IDs no intervalo 337045–337068. Os 12 itens reexportados permaneceram pixel a pixel idênticos aos PNGs efetivamente importados. Validação profunda e sincronização oficial de 37 destinos aprovadas para servidor, client PC, mobile, RME-NARUTO e NWO-STUDIO. Fontes, manifesto e reexportações arquivados em `importados/cortinas-invertidas-novas-20261128/`.

## 28/11/2026 - Pergaminhos de missão da Kasumi

Criados Pergaminho de Técnicas Doton (SID 27777, CID 26892) e Pergaminho de Selamentos de Iwa (SID 27778, CID 26893) a partir dos CIDs 3173 e 3174. Sprites estáticas de 32 × 32 px com sombras e luz nas dobras, lacres e extremidades. Transparência, silhueta e propriedades das referências preservadas.

Versão imutável testada 20261128-183638-449335. Sprite IDs 337069 e 337070. Validação dos pixels, dos SpriteHashes e das cópias concluída em 37 destinos, incluindo os RARs. PNGs de base, PNGs usados e manifesto em importados/kasumi-scrolls-20261128/.

## 28/11/2026 - Sincronização do mapa oficial de 27/11

Adotado no NWO-ASSETS o mapa de 27/11 extraído pelo usuário em data/world do servidor. O OTBM operacional, o OTBM do NWO-STUDIO e o conteúdo do RAR do Studio passaram a ter o mesmo SHA-256 do OTBM e do ZIP do servidor, FC11764A178D1150A58DC7AEA8D7B712707E429CA13695C958A179BD889C10E2.

Versão anterior arquivada e testada em 20261128-231348-434729. Validação profunda sem erros ou avisos, 37 destinos conferidos e RAR testado. Relatórios adopt-server-map-20261127-sync-20261128.json, sync-runtime-server-map-20261127-sync-20261128.json e verify-server-map-20261127-sync-20261128.json.

## 29/11/2026 — Pergaminho de Água, Diário de Renji e portais da Magma Dungeon

Adicionados o Pergaminho de Água (SID 27779, CID 26894) e o Diário de Renji (SID 27780, CID 26895). O pergaminho usa a aparência provisória do item 14470 e o diário usa a aparência preparada no item 11470. As fontes e os manifestos estão em `importados/renji-itens-20261129/`.

Os quatro pisos de entrada e os quatro de saída da Magma Dungeon usam o Action ID 45125 e as animações já usadas nos outros portais. O mapa do servidor foi conferido com o ZIP e as cópias do NWO-ASSETS e do NWO-STUDIO. As versões 20261129-144141-768114 e 20261129-145410-551984 preservam as duas etapas de importação. A sincronização conferiu 37 destinos e a validação profunda passou sem erros.

## 29/11/2026 — Cadastro das cinco Pills com as artes já importadas

Foram usados os SIDs e CIDs Kai 11477/10593, Vitality 11479/10595, Chakra Guard 11480/10596, Shunshin 11481/10597 e Soldier 11482/10598. As PNGs originais e as animações estão em `importados/items-sprites-20261127/`.

A Kai passou a funcionar com uso direto e pilha. Nome e descrição foram cadastrados no XML das cinco Pills. Os máximos do catálogo seguem SID 27780 e CID 26895. O SPR mantém o SHA-256 `9b53827762b97066e4305d212a3bbf6e286d6ea45d175f30d5a69f6c29078d23`.

O NWO-ASSETS restaurou a versão anterior ao lote duplicado antes da sincronização. A auditoria está em `reports/pills-reuse-rollback-20261129.json`, a alteração da Kai em `reports/pills-kai-properties-20261129.json` e a sincronização em `reports/pills-sync-runtime-20261129.json`.


## 30/11/2026 — Aparência do TP Nami no Kuni

Aplicada a sprite em azul-petróleo e verde-água ao Teleport Scroll Nami no Kuni (SID 26954, CID 26069). O layout original de 32 × 32 e as propriedades DAT/OTB foram preservados.

O PNG e o manifesto estão em importados/tp-nami-no-kuni-20261130/. A versão 20261130-113429-692059 foi testada antes da importação. A sincronização conferiu os hashes de 37 cópias e testou os três pacotes RAR. Os relatórios estão em reports/import-tp-nami-no-kuni-20261130.json e reports/sync-runtime-tp-nami-no-kuni-20261130.json.

## 30/11/2026 — Novas aparências do baú enterrado

Substituídas somente as aparências dos Server IDs 27719–27725, vinculados aos Client IDs 26834–26840. As sete etapas permanecem estáticas em 96 × 96 px, preservando integralmente as propriedades DAT/OTB, os registros não alvo e o mapa.

Versão imutável testada `20261130-130840-122705`; acrescentados 63 Sprite IDs no intervalo 337076–337138. As sete reexportações ficaram pixel a pixel idênticas aos PNGs aprovados. Validação profunda e sincronização oficial de 37 destinos aprovadas para servidor, client PC, mobile, RME-NARUTO e NWO-STUDIO. Fontes, manifesto e reexportações arquivados em `importados/bau-enterrado-remakes-20261130/`.

## 01/12/2026 — Loot e escadas de Iwagakure

- Importados Fighter Tails (27781), Wanderer's Hat (27782) e Honey Pot (27783) com as propriedades das referências e os PNGs conferidos. A cauda original dos lagartos foi restaurada e a Stonewalker Shoes pode ser coletada. O degrau 25327 usa floorchange northex nas 17 posições do mapa oficial.
- A validação profunda e a sincronização dos 37 destinos estão documentadas em reports/completion-iwa-retest-20261201.json e reports/sync-iwa-stairs-retest-20261201.json. As fontes usadas estão em importados/iwa-retest-20261201.

## 02/12/2026 — Asa de Abelha para O Aroma do Enxame

Cadastrada a Asa de Abelha no SID 11469 (CID 10585) para o drop da Iwa Bee e a entrega ao Pesquisador Naoto. Foi mantida a aparência estática 32 × 32 de `ASA_ABELHA.png` e foram preservados DAT, SPR, OTB e mapa.

Validação profunda em `reports/validation-naoto-bee-wing-20261202.json` e sincronização em `reports/sync-runtime-naoto-bee-wing-20261202.json`.

## 02/12/2026 — Restauração dos spawns de Iwagakure

Repostos 535 monstros do mapa oficial de antes do commit `53e971cf`. As 21 entradas restantes de Dirt Samurai passaram a usar Dirt Pugilist II. Foram retirados os 84 Chakra Golems do lote de 29/11, preservando os 720 anteriores. Dos 29 pontos deslocados, 19 ficaram em um SQM adjacente e dez entre 2 e 10 SQMs no mesmo andar.

O XML de spawn passou de 12.648 para 13.099 monstros. O OTBM oficial e o ZIP permaneceram com os mesmos hashes. A auditoria de posições está em `reports/spawn-restoration-iwagakure-20261202.json` e a validação final em `reports/validation-spawn-restoration-iwagakure-20261202.json`.

## 02/12/2026 — Subida das escadas de Iwagakure

Os Server IDs 25326, 25328, 25330 e 25332 passam a subir para norte, sul, oeste e leste, respectivamente, conforme as rampas 23033 a 23040. Os Server IDs 25327, 25329, 25331 e 25333 ficam apenas com a elevação 8 já cadastrada. A cópia operacional foi alinhada pelo NWO-ASSETS ao mapa oficial do servidor.

Validação profunda e sincronização em `reports/sync-runtime-escadas-25326-25333.json`.

## 02/12/2026 — Fendas de Renji e talismãs dos Fang

- O mapa oficial passou a usar as fendas acesas 27761–27764 em (550, 621, 8), (607, 560, 8), (650, 466, 8) e (729, 444, 8). O servidor apresenta as aparências resfriadas 27757–27760 individualmente conforme o avanço de cada personagem.
- O XML dos talismãs Isha (26943), Nin (26944) e Goju (26945) identifica Konoha, Suna e Iwa respectivamente.
- Versão anterior ao ajuste em `versions/20261202-212034-848979`. A auditoria do mapa está em `reports/renji-fissures-20261202.json`. A validação e a sincronização estão em `reports/validation-final-renji-fang-20261202.json` e `reports/sync-runtime-renji-fang-20261202.json`.

## 02/12/2026 — Dungeon Stamina Potion do conversor de Upgrade

- Item pessoal de armazenamento de energia, SID 27784, CID 26899. O PNG de 32 × 32 usa a arte original de `dg-stamina-potion.png`, antes importada para 14625/13746. A nova unidade usa as propriedades DAT/OTB do frasco não empilhável 7636/285.
- Manifesto e PNG em `importados/dungeon-stamina-potion-20261202/`. Versão anterior em `versions/20261202-221318-847583/`. A importação, a validação profunda e a sincronização foram aprovadas em `reports/import-dungeon-stamina-potion-20261202.json`, `reports/validation-dungeon-stamina-potion-20261202.json` e `reports/sync-runtime-dungeon-stamina-potion-20261202.json`.

## 03/12/2026 — Itens de missão e outfits de NPCs

- Substituídas somente as aparências do Pano de Uruchi (SID 11573, CID 10696) e do Pergaminho de Água (SID 27779, CID 26894).
- Criados os itens Lenço Ensanguentado (27785/26900), Pergaminho de Ar (27786/26901), Pergaminho de Fogo (27787/26902), Pergaminho de Terra (27788/26903), duas Placas dos Mercenários (27789/26904 e 27790/26905), Selo na Parede (27791/26906) e Fenda Magmática Resfriada (27792/26907). A fenda resfriada clona as propriedades do SID 25871.
- Adicionadas as outfits reservadas Caolho (1585), Nagi (1586), Jin (1587), Rykon (1588) e Gantetsu (1589). As folhas separadas de frente/lado foram compostas deterministicamente, sem interpolação ou suavização.
- O Pergaminho de Água agora transforma temporariamente o SID 25871 no novo SID 27792. As versões imutáveis são `20261203-040901-655203`, `20261203-041039-001611` e `20261203-041157-495792`.
- Os PNGs reexportados ficaram pixel a pixel idênticos às fontes efetivamente importadas. Validação profunda sem erros ou avisos e sincronização oficial de 37 destinos aprovadas em `reports/validation-final-items-outfits-20261203.json` e `reports/sync-runtime-items-outfits-20261203.json`.

## 03/12/2026 — Selo da passagem dos Kamizuru

- O Selo na Parede, SID 27791 e CID 26906, foi colocado em (561, 256, 9) sobre a parede existente da missão O Aroma do Enxame. A auditoria encontrou uma única posição modificada. A entrada leva a (561, 256, 10). A corda já existente em (560, 256, 10) recebeu o destino (561, 257, 9) pelo script do servidor.
- A versão do mapa anterior à inclusão é `20261203-061821-533653`. O mapa oficial, a cópia operacional, o mapa do Studio e o OTBM contido no ZIP do servidor foram conferidos com SHA-256 `0c413448aa3f74c02fb20d6fda00cbc9462f9a2547afa3407ebe7122cac8ef4a`. Os relatórios são `reports/publication-enxame-selo-20261203.json`, `reports/validation-enxame-selo-20261203.json`, `reports/sync-runtime-enxame-selo-20261203.json` e `reports/server-zip-enxame-selo-20261203.json`.


## 03/12/2026 — Pergaminhos de Retorno

- Substituídos os nomes e as descrições no XML de oito itens existentes. Konoha (14619/13740 e 26949/26064), Suna (14621/13742 e 26950/26065), Iwa (14617/13738 e 26951/26066) e Kumo (14620/13741 e 26952/26067). Os pares indicam Server ID/Client ID. A finalidade permanece o teleporte regional e o catálogo do servidor foi atualizado.
- A operação usa as aparências originais, sem PNG de entrada ou alteração de formato, dimensões, propriedades DAT/OTB ou mapa.
- A validação profunda e a sincronização oficial foram aprovadas em reports/validation-return-scrolls-20261203.json e reports/sync-runtime-return-scrolls-20261203.json.

- Configurado o deslocamento de 32 × 32 pixels para o efeito 295 da canalização dos Pergaminhos de Retorno. O `effects.otml` foi sincronizado com PC, mobile e NWO-STUDIO. Validação profunda e sincronização em `reports/validation-effect-295-offset-final.json` e `reports/sync-runtime-effect-295-offset.json`.

## 04/12/2026 — Passagem dos Kamizuru em O Aroma do Enxame

O mapa oficial do servidor recebeu o selo 27791 (CID 26906) em (561, 256, 9) e a sala original de 1.444 SQMs no andar 10, com chegada em (561, 256, 10) e corda em (560, 256, 10). A auditoria confirmou a integridade dos 8.764.521 SQMs fora da edição e dos metadados. O ZIP do servidor e o mapa do NWO-STUDIO foram sincronizados e conferidos.

Versão anterior à edição `20261204-013952-092559`. Resultado em [relatório de validação e sincronização](reports/resultado-enxame-passagem-20261204-013455-620187.json).

## 08/12/2026 — Descrições das pinturas de Emiko

- Atualizado somente o texto das Pinturas Incompletas I, II e III. Os pares SID/CID são 26959/26074, 26960/26075 e 26961/26076. As descrições trazem pistas sem revelar os locais.
- Validação profunda e sincronização aprovada nos relatórios `reports/validation-emiko-qa-20261208.json` e `reports/sync-runtime-emiko-qa-20261208.json`.

## 13/12/2026 — Nomes e efeitos dos NPCs de missão

- Ajustados os nomes de 16 outfits em `creatures.otml` e deslocados os três indicadores de missão em `effects.otml`. Os metadados sincronizados foram conferidos em PC, mobile e NWO-STUDIO. Relatórios em `reports/validation-npc-mission-alignment-final-20261213.json` e `reports/sync-npc-mission-alignment-metadata-20261213.json`.

## 18/12/2026 — Prioridade visual do Pilar Grande da Colmeia

- SID 28019, CID 27134. Troca de On Bottom para On Top no DAT e de prioridade 2 para 3 no OTB, com a aparência de 128 × 128, o SpriteHash, a colisão e as demais propriedades preservados.
- Versão anterior em `versions/20261218-214126-844335/`. Validação profunda e sincronização dos 37 destinos aprovadas em `reports/validation-final-pilar-28019-on-top-20261218.json` e `reports/sync-runtime-pilar-28019-on-top-20261218.json`. A cópia operacional do mapa foi alinhada à revisão oficial antes da alteração.

- Incorporados os 13 registros de Poça de Mel já publicados no servidor (`28020–28032`), com Client IDs existentes e SpriteHash conferido. Relatório `reports/adopt-remote-honey-aliases-pilar-28019-20261218.json`.

- A sincronização do catálogo mesclado foi validada em `reports/sync-runtime-pilar-28019-remote-aliases-20261218.json`.

## 19/12/2026 — Alinhamento dos nomes e barras de vida dos monstros

- Corrigido `name-displacement` de 157 outfits e de dois itens usados como aparência de monstro (159 aparências, 240 registros de formas normais/estreladas). Os offsets foram medidos pelos pixels das sprites e pela fórmula de posicionamento dos clients. Os nomes de Akamaru e Koji compartilham estas aparências. Os valores foram ajustados para manter margem mínima de 3 pixels nos frames auditados.
- Incorporada a propriedade `floor-span: 2` do CID 27134 já publicada nos clients. Na auditoria final, as 243 formas visíveis com pixels ficaram dentro da faixa, 19 têm informações ocultas e `narutosummon` (192) não tem pixels na aparência.
- A validação profunda e a sincronização dos 37 destinos passaram. Manifesto `manifests/name-displacement-mobs-20261219.csv`; relatórios `reports/aplicacao-name-displacement-mobs-20261219.json`, `reports/verify-name-displacement-mobs-20261219.json` e `reports/sync-runtime-name-displacement-mobs-20261219.json`.


## 19/12/2026 — Outfit Golem Magma

- Importado o Outfit ID 1053, com referência de layout 1032, 64 × 64 por frame, quatro direções, oito frames por grupo e duração de 100 ms. Ajustado `name-displacement: -12 -28`. O PNG original foi importado sem transformações e arquivado em `importados/golem-magma-20261219/`.
- Versão `20261219-175429-451384`. Pixels, transparência e outros registros DAT preservados. Validação profunda e sincronização dos 37 destinos aprovadas. Relatórios `reports/import-golem-magma-20261219.json`, `reports/verify-golem-magma-20261219.json`, `reports/validation-final-golem-magma-20261219.json` e `reports/sync-runtime-golem-magma-20261219.json`.

## 19/12/2026 — Normalização da outfit Boss Boneco de Neve (1555)

- Removidos os metadados herdados de Naruto JS (`async-outfit`, `hidecreatureinfo` e `linked-outfit: 2252`) que trocavam a aparência ao final da animação. Ajustado `name-displacement: -36 -71` conforme os pixels. Os seis frames de 140 ms por grupo, ciclo contínuo e os binários DAT, SPR, OTB, XML e OTBM foram preservados.
- Validação profunda e 37 destinos conferidos, incluindo desktop, mobile e NWO-STUDIO. Relatórios `reports/correction-boneco-neve-1555-20261219.json`, `reports/validation-final-boneco-neve-1555-20261219.json` e `reports/sync-runtime-boneco-neve-1555-20261219.json`.

## 19/12/2026 — Materiais de Iwagakure

- Importados sete materiais empilháveis como IDs novos a partir de Stone Dust (SID 27718/CID 26833): Red Piece of Cloth 28033/27135, Blue Piece of Cloth 28034/27136, Brown Piece of Cloth 28035/27137, Black Piece of Cloth 28036/27138, Yellow Piece of Cloth 28037/27139, Cera de Abelha 28038/27140 e Fragmento de Katana 28039/27141. Todos são coletáveis, comercializáveis e usam PNGs originais de 32 × 32. Preservados os registros anteriores do DAT/OTB e o payload de sprites antigos; os nomes, plurais e artigos XML foram definidos apenas nos novos itens.
- Versão imutável `20261219-200336-049192`. Dry-run, pixels reexportados, SpriteHash, propriedades, mapa e validação profunda aprovados sem erros ou avisos. Os 37 destinos, RARs e ZIPs derivados do mapa oficial foram conferidos. Originais e manifestos em `importados/cloth-drops-iwa-20261219/`; relatórios `reports/import-cloth-drops-iwa-20261219.json`, `reports/verify-cloth-drops-iwa-20261219.json`, `reports/validation-final-cloth-drops-iwa-20261219.json`, `reports/sync-runtime-cloth-drops-iwa-20261219.json` e `reports/sync-map-zip-cloth-drops-iwa-20261219.json`.

## 19/12/2026 — Remake dos pilares e novos alimentos e placas de fogo

- Substituídos o Pilar da Colmeia (SID 27987/CID 27102), a outfit estática 1554 e o Pilar Grande (SID 28019/CID 27134). A versão grande preservou a composição de duas peças e prioridade On Top, assim como as propriedades DAT/OTB e o comportamento existente.
- Criados oito itens novos: pilar destruído 28040/27142 (base 27989, sólido e fixo); Peixe Grelhado 28041/27143, Sashimi de Fugu 28042/27144 e Unagi ao Molho 28043/27145 (base 14654, empilhável e utilizável, sem descrição de cura herdada); variantes das placas 28044–28047/27146–27149 (bases 27914–27917, animações de três frames a 100 ms onde aplicável).
- Versões imutáveis 20261219-203135-158115, 20261219-203238-542484, 20261219-203500-670776. Pixels, SpriteHash, propriedades, mapa e validação profunda conferidos sem erros ou avisos. Sincronização dos 37 destinos concluída. Originais e manifestos arquivados em `importados/pilares-alimentos-placas-20261219/`. Relatórios `reports/verify-pilares-alimentos-placas-20261219.json`, `reports/validation-final-pilares-alimentos-placas-20261219.json` e `reports/sync-runtime-pilares-alimentos-placas-20261219.json`.


## 19/12/2026 — Efeitos de Magma e Iwagakure

- Adicionados nove novos efeitos: 3498 explosão (10 frames, 224 × 224, deslocamento 96 96), 3499 meteoro grande (5, 192 × 192), 3500 meteoro pequeno (5, 96 × 96), 3501 início da poça de lava (6, 160 × 160), 3502 fim da poça de lava (4, 160 × 160), 3503 rachadura (12, 128 × 128), 3504 escudo subindo (3, 128 × 128), 3505 escudo loop (10, 128 × 128), 3506 escudo caindo (4, 128 × 128). Todos com 100 ms por frame. O loop de lava já está disponível no efeito 3456.
- Versão `20261219-225704-355799`. Pixels, durações e registros anteriores preservados, validação profunda sem erros ou avisos e 37 destinos conferidos. PNGs e manifesto arquivados em `importados/efeitos-magma-iwa-20261219/`; relatórios `reports/import-efeitos-magma-iwa-20261219.json`, `reports/verify-efeitos-magma-iwa-20261219.json`, `reports/validation-final-efeitos-magma-iwa-20261219.json` e `reports/sync-runtime-efeitos-magma-iwa-20261219.json`.

## 20/12/2026 — Sincronização da nova revisão do mapa oficial

- Adotado o mapa oficial do servidor SHA-256 `E6583E6E7ABFE241679990EDB5FD25573676276EB449B67FDCC734BDA8997221`. ZIP criado pelo arquivador do NWO-ASSETS, SHA-256 `235AF5B8C2E9123778BA7A6095E69C3365C228E40F592919644158B09E276B9E`, com uma única entrada mapanovo.otbm. Cópias do OTBM e ZIP do servidor, NWO-ASSETS e NWO-STUDIO verificadas; RAR do Studio com o mesmo mapa. Versão anterior imutável `20261220-015739-168387`. Validação profunda sem erros ou avisos e 37 destinos conferidos. Relatórios `reports/adopt-mapa-canonico-20261220.json`, `reports/validation-final-mapa-canonico-20261220.json`, `reports/sync-mapa-canonico-20261220.json` e `reports/sync-runtime-mapa-canonico-20261220.json`.

## 20/12/2026 — Minimapas da nova revisão do mapa oficial

- Regenerados os minimapas OTMM do desktop e mobile com SHA-256 `618CDFFA842C52271E9234BE6B08DE9AA2AFC6A73D7983AD93D703BEBDE96549`. Atualizado o minimapa 3D com 18 quadrantes alterados e 3 arquivos de região regravados. Conferidos todos os 2.318 blocos do pacote e 174 spawns de Water Assassin. A reutilização incremental foi validada pela preservação dos itens, sprites anteriores, OTB e OTML durante a importação exclusiva de efeitos. Mapa de origem `E6583E6E7ABFE241679990EDB5FD25573676276EB449B67FDCC734BDA8997221`. Relatório `reports/minimap-publicacao-20261220.json`.

## 20/12/2026 — Sincronização da revisão das 02h30 do mapa oficial

- Adotado o OTBM oficial do servidor com SHA-256 `D796BC03C081C59107D333D1B663B92C1F1B404489AB6B73FB1146AE6F0F62AE`. Recriados e conferidos os três `mapanovo.zip` (servidor, NWO-ASSETS e NWO-STUDIO), SHA-256 `A9117BB8F7CFE14DEAA2B0AAAB2DC0EE472AE89A931AB273FA2C5E63673EB621`, com uma única entrada `mapanovo.otbm`. RAR do Studio recriado e testado.
- Backup imutável `20261220-024020-041934`. Validação profunda sem erros ou avisos, 37 destinos de runtime verificados e referência SPR do RME aprovada. Relatórios `reports/adopt-mapa-canonico-20261220-023944.json`, `reports/validation-final-mapa-canonico-20261220-023944.json`, `reports/sync-runtime-mapa-canonico-20261220-023944.json` e `reports/sync-mapa-canonico-20261220-023944.json`.

## 20/12/2026 — Bee Toxin e conclusão dos drops de Iwagakure

- Adicionado Bee Toxin (SID 28048 / CID 27150), material empilhável, coletável, móvel e negociável no Market. Sprite estática 32 × 32, propriedades clonadas de Stone Dust (27718 / 26833). A Kamizuru Bee recebe até uma unidade com 40% de chance-base, conforme aprovação do Wedson. Conferidos os 18 registros de drops do card #241, incluindo tecidos, cera, fragmento de katana, toxina, remoções de Bone/Stone Dust das abelhas e as quantidades de Granite Shuriken.
- Versão imutável `20261220-025058-596247`. Validação profunda sem erros ou avisos; pixels conferidos por exportação; 37 destinos sincronizados e nova referência SPR do RME confirmada no TESTESERVER. O mapa oficial foi preservado. Entrada e manifesto em `importados/bee-toxin-20261220/`. Relatórios `reports/import-bee-toxin-20261220.json`, `reports/verify-bee-toxin-20261220.json`, `reports/validation-final-bee-toxin-20261220.json`, `reports/sync-runtime-bee-toxin-20261220.json`, `reports/verify-drops-iwagakure-bee-toxin-20261220.json` e `reports/rme-reference-bee-toxin-20261220.json`.

## 20/12/2026 — Sincronização da revisão das 03h05 do mapa oficial

- Adotado o OTBM oficial com SHA-256 `D0E23B447E3525F8E2D1DDD1361297248BC854818B0717DD7993470C490222E8`. Atualizados os ZIPs do servidor, NWO-ASSETS e NWO-STUDIO, SHA-256 `B9611CA31354C06268E6F7073849E6122ECDFBEF90D2939022A2E8BCFB7E4146`, além do RAR do Studio testado e conferido.
- Backup imutável `20261220-030659-083667`. Validação profunda aprovada sem erros ou avisos, 37 destinos sincronizados e referência SPR do RME validada. Relatórios `reports/adopt-mapa-canonico-20261220-030618.json`, `reports/validation-final-mapa-canonico-20261220-030618.json`, `reports/sync-runtime-mapa-canonico-20261220-030618.json` e `reports/sync-mapa-canonico-20261220-030618.json`.

## 20/12/2026 — Sincronização da revisão das 04h25 do mapa oficial

- Adotado o OTBM oficial com SHA-256 `8C7453FFAC4044DBDD438DF3A5C7B7BAE62C72E83DB95240EC1B78B45C79E1B9`. Atualizados os ZIPs do servidor, NWO-ASSETS e NWO-STUDIO, SHA-256 `9F2C74CD141358614A8D37107A2D467573A68431B337606CACFBA998E7F0C66A`, além do RAR do Studio testado e conferido.
- Backup imutável `20261220-042834-769428`. Validação profunda aprovada sem erros ou avisos, 37 destinos sincronizados e referência SPR do RME validada. Relatórios `reports/adopt-mapa-canonico-20261220-042743.json`, `reports/validation-final-mapa-canonico-20261220-042743.json`, `reports/sync-runtime-mapa-canonico-20261220-042743.json` e `reports/sync-mapa-canonico-20261220-042743.json`.

## 20/12/2026 — Sincronização da revisão das 05h27 do mapa oficial

- Adotado o OTBM oficial com SHA-256 `6A221F06B297AA817DE076310FA479D45018CB10E8FD9AC6D4FE85D20D584387`. Atualizados os ZIPs do servidor, NWO-ASSETS e NWO-STUDIO, SHA-256 `03952DF38ABE64FDE6F4B3665373070DEFD7E2A4603D1C751FF8D35B85BCFA58`, além do RAR do Studio testado e conferido.
- Backup imutável `20261220-052840-293573`. Validação profunda aprovada sem erros ou avisos, 37 destinos sincronizados e referência SPR do RME validada. Relatórios `reports/adopt-mapa-canonico-20261220-052802.json`, `reports/validation-final-mapa-canonico-20261220-052802.json`, `reports/sync-runtime-mapa-canonico-20261220-052802.json` e `reports/sync-mapa-canonico-20261220-052802.json`.

## 20/12/2026 — Granite Shuriken como munição

- Atualizado o cadastro existente em `assets/items/items.xml` para o SID 24310, CID 23425. A Granite usa o slot de munição, a categoria shuriken e informa o nível 350 e o bônus de 300 de dano. A sprite, o DAT, o SPR, o OTB e o mapa permanecem iguais.
- A validação profunda passou sem erros ou avisos. Foram conferidos os hashes dos 37 destinos e a referência do SPR do RME. Apenas os XMLs do servidor, RME e NWO-STUDIO precisaram de atualização.
- Relatórios em `reports/baseline-granite-ammo-20261220-055313.json`, `reports/plan-granite-ammo-20261220-055313-tooltip.json`, `reports/validation-granite-ammo-20261220-055313-tooltip.json` e `reports/sync-granite-ammo-20261220-055313-tooltip.json`.

## 21/12/2026 — Recuperação do Red cloth original

- Criado Red cloth (SID 28049 / CID 27151), empilhável, coletável, móvel e negociável no Market, com as propriedades do Blue cloth (11569 / 10692). A aparência 32 × 32 foi recuperada pixel a pixel do CID 10696 da versão `20261203-040901-655203`, imediatamente anterior à substituição pelo Pano de Uruchi. O SID 11573 / CID 10696 preserva a aparência e a configuração de missão atuais.
- Catálogo `data/generated/items.lua` corrigido nas três tabelas. Red cloth resolve para 28049, Pano de Uruchi para 11573. Backup imutável da importação `20261221-053714-484411`. Validação profunda aprovada sem avisos ou erros; 37 destinos sincronizados e referência SPR do RME confirmada no TESTESERVER. Mapa oficial preservado. Entrada e manifesto em `importados/red-cloth-original-20261221/`. Relatórios `reports/import-red-cloth-original-20261221.json`, `reports/verify-red-cloth-original-20261221.json`, `reports/catalogo-red-cloth-original-20261221.json`, `reports/validation-final-red-cloth-original-20261221.json`, `reports/sync-runtime-red-cloth-original-20261221.json` e `reports/rme-reference-red-cloth-original-20261221.json`.

## 21/12/2026 — Ajuste de Protect All do Mist Survivor

- Os quatro itens receberam os valores aprovados de `absorbPercentAll` e descrições correspondentes: Hood (SID/CID 24293/23408) 4→2%, Armor (24294/23409) 5→3%, Legs (24295/23410) 3→2% e Boots (24296/23411) 3→1%. Total de 15% para 8%.
- Validações profundas inicial e final sem erros ou avisos, 37 destinos conferidos e referência SPR do RME aprovada. DAT, SPR, OTB, mapa e os cinco OTML canônicos tiveram hashes preservados. Relatórios `reports/validation-before-mist-survivor-protect-20261221.json`, `reports/validation-final-mist-survivor-protect-20261221.json`, `reports/verify-mist-survivor-protect-20261221.json` e `reports/sync-runtime-mist-survivor-protect-20261221.json`.

## 22/12/2026 — Mapa de Iwagakure e decoração de Natal

- O pacote do servidor acompanha o cadastro de 69 casas de Iwagakure e duas posições de decoração natalina. Os três ZIPs do servidor, NWO-ASSETS e NWO-STUDIO contêm somente o mapa oficial, com SHA-256 do OTBM `B85C245ADA128868CBD15B5C1994200EA3AFD8BB5CCD787E7AF8EC96038E700B` e do ZIP `205C9DB0C06686D7E25F469644B3C9D23127A901717628A88BD86F11B1BC36EE`.
- Os 231 cadastros de casas conferem com as respectivas áreas caminháveis. O mapa usa 10.634 IDs distintos de itens, todos presentes no OTB. Nenhum pertence à faixa de 50 IDs livres apontada na validação.
- Backup `20261222-055517-253796`. A validação profunda, o RAR do mapa do Studio e a referência SPR do RME passaram na conferência. Os relatórios estão em `reports/archives-mapa-zip-20261222-b85c24.json` e `reports/validation-final-mapa-zip-20261222-b85c24.json`.

## 26/12/2026 — Descrições de itens de missão

- Corrigidas 16 descrições em items.xml de itens do Velho Pescador, de Hiroto, de Kino Isan, do Médico Fuudo e de Mayu. Removidas notas de teste e corrigida a acentuação. SIDs 26962 a 26973, 26979, 26980, 27044 e 27045. CIDs 26077 a 26088, 26094, 26095, 26159 e 26160. Sem alteração de PNG, DAT, SPR, OTB, mapa ou regras de missão.
- Textos compatíveis com ISO-8859-1. XML em UTF-8 sincronizado com o servidor, o RME e o NWO-STUDIO. Conferidos os 37 destinos e a referência do SPR do RME. Validação profunda sem erros, com o mesmo aviso anterior de 50 lacunas de SID. Relatórios em reports/textos-missoes-1798307191435-final.json e reports/textos-missoes-1798307191435-sync.json.

## 26/12/2026 — Kurenai E4 (#592)

- Efeitos 3531 (Clássica), 3532 (Easter), 3533 (Rabbit) e 3534 (Noel). O recorte de cada outfit acompanha o desaparecimento da Shippuden nos cinco primeiros quadros. Nove quadros 96×96 a 100 ms, deslocamento 24 24. Mantidos os efeitos 1375, 1376, 1377, 2100 e 3240.
- Sprites 358166–358469. Versão 20261226-184822-298080. Originais exportados em export/kurenai-592, folhas e manifesto em importados/kurenai-e4-592. Relatórios em reports/import-kurenai-e4-592.json, reports/validation-final-kurenai-e4-592.json e reports/sync-runtime-kurenai-e4-592.json.
- Validação profunda sem erros, aviso anterior de 50 lacunas de SID. Sincronização dos 37 destinos concluída e SPR do RME enviado e conferido. Reteste visual em jogo pendente.

## 26/12/2026 — Prorrogação dos Guizos de dezembro

- Atualizado o prazo na descrição do Kakashi's Guizos (SID 28110, CID 27157). Distribuição e ativação até 01/01/2027 às 23h59, inclusive, no horário do servidor. O treino duplo termina também em 02/01/2027 às 00h. Sem alterações em PNG, DAT, SPR, OTB ou mapa.
- XML sincronizado com servidor, RME e NWO-STUDIO. Validados os 37 destinos e a referência do SPR do RME. Validação profunda sem erros, com o aviso anterior de 50 lacunas de SID. Relatórios em reports/guizos-prazo-1798330093121-final.json e reports/guizos-prazo-1798330093121-sync.json.

## 28/12/2026 — Kankuro Natalino no Sanshou (E3)

- Nova outfit 1593 para a reativação do E3 com a skin 437. A primeira ativação continua invocando o Sanshou. O Kid 37 mantém a 1530 e as demais skins, inclusive a Noel 469, mantêm a 1529. O fim dos sete segundos e o E4 restauram a aparência anterior.
- Folha aprovada em importados/kankuro-e3-20261228 junto com outfit.csv. Quatro direções de 96×96, oito quadros de repouso a 100 ms e oito de caminhada a 300 ms, conforme a 1529. Deslocamentos de nome -36 -19 e de outfit 32 32. Sprites 358551–359062. Versão 20261228-204546-912293. Os 64 quadros reexportados coincidem com o PNG original.
- Adoção da cópia oficial b7ea95c9a8c2 sem edição do mapa do servidor. Versão anterior 20261228-204101-447237. ZIP operacional alinhado. OTB e XML inalterados. Validação profunda sem erros, mantido o aviso anterior de 50 lacunas de SID. Conferidos os 37 destinos, os RARs e a referência do SPR no RME após envio.
- Relatórios em reports/import-kankuro-e3-20261228.json, reports/validation-final-kankuro-e3-20261228.json e reports/sync-runtime-kankuro-e3-20261228.json. Testes Lua do E3 aprovados. Conferência visual em jogo pendente.

## 28/12/2026 — Descrições das pills de combate

- Atualizadas as descrições das cinco pills vendidas pelo Ryuji. Kai (11477) informa recarga de 30 s. Shunshin (11481) informa +100 de velocidade por 15 s e recarga de 90 s. Vitality (11479), Chakra Guard (11480) e Soldier (11482) duram 60 s com recarga de 120 s desde o uso. Chakra Guard reduz o custo dos jutsus em 20%.
- Conferidos os cinco pares de IDs no OTB e as 15 entradas do catálogo Lua. O sincronizador atualizou somente o XML do servidor, RME e NWO-STUDIO. Conferidos os 37 destinos e a referência do SPR do RME. DAT, SPR, OTB e mapa preservados.
- Validação profunda sem erros. Permanece o aviso anterior de 50 lacunas entre Server IDs. Relatórios em reports/combat-pills-20261228-2327-plan.json, reports/combat-pills-20261228-2327-before.json, reports/combat-pills-20261228-2327-final.json e reports/combat-pills-20261228-2327-sync.json.

## 29/12/2026 — Imunidade da Kai Pill

- O tooltip do item 11477 (CID 10593) informa que o uso remove atordoamento, lentidão e embriaguez e protege contra os três efeitos por 1,5 segundo. Recarga mantida em 30 segundos.
- Validado o vínculo no OTB e conferidas as três entradas no catálogo Lua. O sincronizador atualizou somente o XML no servidor, RME e NWO-STUDIO. Os 37 destinos e a referência do SPR no RME foram verificados. DAT, SPR, OTB e mapa permaneceram intactos.
- Validação profunda sem erros. Permanece o aviso anterior de 50 lacunas entre Server IDs. Relatórios em reports/kai-imunidade-20261229-1341-plan.json, reports/kai-imunidade-20261229-1341-before.json, reports/kai-imunidade-20261229-1341-final.json e reports/kai-imunidade-20261229-1341-sync.json.

## 30/12/2026 — Kai Pill sem imunidade após o uso

- Restaurada no XML a descrição do item 11477 (CID 10593), que remove atordoamento, lentidão e embriaguez e tem recarga de 30 segundos. Conferidos o vínculo exclusivo no OTB, as três entradas do catálogo Lua e o XML do servidor, RME e NWO-STUDIO.
- Validação profunda e sincronização aprovadas. DAT, SPR, OTB e mapa preservados. Mantida a configuração local do Tibia.otfi do mobile, igual à do PC. A conferência do SPR no RME passou. Permanece o aviso anterior de 50 lacunas entre Server IDs.
- Relatórios em reports/kai-no-immunity-20261230-plan.json, reports/validation-kai-no-immunity-20261230-before.json, reports/sync-runtime-kai-no-immunity-20261230-before.json, reports/kai-no-immunity-20261230-final.json e reports/kai-no-immunity-20261230-sync.json.

## 01/01/2027 — Aparências das essências de luva e arma

- Corrigida a inversão visual de Gloves Forge Essence (SID 26941, CID 26056) e Weapon Forge Essence (SID 26942, CID 26057). Preservados os IDs, as propriedades, as receitas e os 159 quadros de 11,2 segundos por ciclo em cada item.
- Os 318 quadros exportados conferem com os PNGs de origem trocados. O DAT e o SPR receberam as aparências, e somente o SpriteHash mudou nos dois registros do OTB. XML e mapa preservados.
- Versão 20270101-222358-766163 testada. Validação profunda sem erros, mantido o aviso prévio de 50 lacunas nos Server IDs. Conferidos 37 destinos e os arquivos compactados. SPR confirmado no TESTESERVER e referência do RME verificada.
- Manifesto em importados/forge-essences-20270101-2220/manifest.csv. Relatórios em reports/forge-essences-20270101-2220-plan.json, reports/import-forge-essences-20270101-2220.json, reports/forge-essences-20270101-2220-pixels.json, reports/sync-forge-essences-20270101-2220.json e reports/validation-final-forge-essences-20270101-2220.json.
