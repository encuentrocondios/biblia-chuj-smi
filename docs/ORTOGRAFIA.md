# Reglas de ortografía del texto

Reglas vigentes para `CHSM.xml`, con su fuente, ejemplos, excepciones y la herramienta que las aplica. Es la referencia para continuar el trabajo: una regla nueva se escribe aquí el mismo día en que se decide.

## Cómo se decide

1. **Primero los datos.** Todo cambio, lo proponga quien lo proponga, se coteja antes de aplicarlo: versículo completo, español (Reina-Valera 1909, `SPARV.xml`), texto original (`git show 2b5b0d3:CHSM.xml`), pasajes paralelos de la misma Biblia y documentos de la ALMG.
2. **Autoridad.** La Academia de Lenguas Mayas (Gramática normativa, Gramática descriptiva, Vocabulario, Sinonimia). Si después de ver la evidencia el hablante revisor dice que una palabra suena de otra forma, manda el hablante y se anota la excepción.
3. **Al preguntar**, se muestra el versículo completo con su español. Una frase suelta se entiende de otra manera. Solo se pregunta lo que los datos no resuelven.
4. **No se cambia la traducción**, solo la ortografía.
5. Una forma casi igual suele ser otra palabra (*tok'wal* «jalar», *tokwal* «duda»): se mira el sentido, no el parecido.
6. La numeración de versículos no siempre coincide con la española; al comparar se revisan también los vecinos.
7. Que una palabra no aparezca en la ALMG no la hace incorrecta: su corpus es pequeño.

Las decisiones palabra por palabra están en `tools/decisiones.tsv` (tipo, antes, después, nota).

## 1. Alfabeto

- 27 signos de la ALMG. No existen en palabras chuj: c, qu, v, q, d, g, z, f, ñ. Conversión: c/qu → k, v → w, d' → t' (*d'a* → *t'a*).
- **nh es una sola letra** (*manh*, *honh*). No se escribe una h detrás de una n si no es esa letra.

## 2. Préstamos y nombres propios

- Conservan su letra: *vino, uva, vaso, copa, cajón, sacerdote, nación, polencía*; David, Eva, Jehová. No se les aplica c → k ni v → w.
- Los prefijos y sufijos chuj sí van en alfabeto ALMG: *snación, sacerdote'ok*.
- Los ya adaptados que la ALMG escribe así se quedan: *tumin, wakax, kalnel, b'uru, koxtal, pan*. *Opisio* se queda así.
- También *servil, pavor, visagre, varanda, alcabar* (decisión del hablante, 26-dic-2026; la ALMG no trae ninguna y el texto original las escribía con c o v).

## 3. Vocales juntas

- Dos vocales no van juntas en una palabra chuj: las separa el saltillo o la h (*k'e'en, xchi'ok, k'uhal, yahelal*). También entre préstamo y sufijo (*spuerta'il*).
- El saltillo es más fuerte y la h más suave: se elige por el sonido. *Tihox* «gemelos» y *Tihoxal* van con h; la ALMG trae *tiyox*, pero el hablante lo rechaza.
- No se aplica dentro de palabras españolas ni de nombres (*tiempo, Israel*).

## 4. Palabras con h inicial

- *Heb'* siempre lleva h, también a inicio de oración. Igual *haxo, hata', hato, haton, halan, hoyan, hanheja'*.
- Sin h: *uke', oye', olan, owal* y las órdenes *ak'ek, ak'em, ak'el*.

## 5. Pronombres libres

Una sola palabra: **ha'in, ha'ach, ha', ha'onh, ha'ex**, también con partículas (*ha'onhxo, ha'innhej*).

## 6. Posesivo

- Junto a la palabra chuj: *hinmam, hak'o'ol, kochonhab', heb'a, hink'inal, hinchay*. Palabras en `tools/posesivos.txt`.
- **Separado ante préstamos sin adaptar**: *ko Diosal, hin gana, he pensar* (decisión del hablante; la ALMG no hace esta excepción). *sDiosal* va junto porque la s no puede ir sola.
- Ante vocal las marcas son w-, h-, y-, k-, hey-: *wixim, hixim, yixim, kixim, heyixim*.
- **«Ha» separado no es «tu»**, señala: *Ha chonhab' Betel chi'* (habla el narrador), *Ha masanil heb'*. Los 254 casos están en `tools/posesivos_separados.tsv`.
- *K'inal* siempre unido (no «k 'inal»).

## 7. Verbo con tiempo

- Tiempo + persona + verbo en una palabra (Gramática normativa, 3.6.3.1), también la 3.ª persona: *ixinwayi, tzink'ulej, olachb'at, ixyal, ix'och, olyak'*. *Heb'* va aparte: *olway heb'*.
- La persona **pierde la h** detrás del tiempo: ix + hin → *ixin-*, tz + hin + ha → *tzina-* (*tzinalak'a'* «me abrazás»).
- Con *max, maj, wan* la palabra de negación o tiempo va aparte y la persona conserva la h: *max hinxiwlaj, max hatak'a'*.
- *Te, komon, wach', am* quedan aparte: *ix te aj winh*.
- Sin excepciones por verbo: *ixab'an* «oíste» va junto y sin h, como *ixwab', ixyab', tzab'i, olyab'* en la ALMG (verbo *ab'* «oír»; *ab'ix* «noticia»). Revisado con el hablante.
- **«Ix» también es «mujer»** y va separado: *ix Eva, ix ha criada*. Listas en `tools/ix_mujer.txt` y `tools/ix_doble.txt`.

## 8. Persona + verbo sin tiempo

- Junto y con h: *manh hachxiwok, syal hink'anan, tzutej hinatanhwani, kob'o'ek*.
- Separado cuando la persona va con la palabra anterior: *ak'b'il hin kot, ay hin och*; y ante préstamos y *te, komon, wach'*.

## 9. Saltillo ante verbo que empieza con vocal: «tú» o «quien»

| Forma | Sentido |
|---|---|
| **tzak'an, ixak'an, olak'an** | tú das, diste, darás |
| **tz'ak'an, ix'ak'an, ol'ak'an** | quien da, dio, dará |
| **tzinik'anb'at** | tú me guiás |
| **tzin'ik'anb'at** | quien me guía |

- *Tzak'an* también es «el que sigue», según el contexto.
- La h de «tú» ante vocal (*hok'i* «llorás») no se escribe detrás del tiempo; por eso Salmos 23:3 es *tzinik'anb'at* y no «tzinhik'anb'at», que además se leería con la letra nh.
- Intransitivos y pasivos llevan saltillo siempre: *ix'och, ol'el, tz'ak'ji*.
- El texto original marcaba la diferencia solo en presente. En pasado y futuro se dedujo por contexto con un clasificador entrenado con los 2,247 casos del presente (96 % de acierto en libros no vistos); los casos de confianza media y los cambios de más riesgo se leyeron uno por uno. Las 1,651 decisiones están en `tools/tu_quien.tsv`; un error se corrige en ese archivo.

## Herramientas y orden

Cada una se corre **una sola vez**, sobre el texto que todavía no tiene esa regla:

```
fix_chuj_ortografia.py → fix_prestamos.py → fix_saltillo.py → aplicar_decisiones.py
fix_pronombres.py → fix_posesivos.py
fix_verbos.py entrada.xml salida.xml informe.tsv
fix_persona.py entrada.xml tools/verbos_evidencia.tsv salida.xml informe.tsv
fix_tu_quien.py entrada.xml tools/tu_quien.tsv salida.xml
```

`fix_chuj_ortografia.py` vuelve a dañar los préstamos: después siempre va `fix_prestamos.py`.

Comprobaciones después de cada cambio: 29,991 versículos, mismas etiquetas, y que solo cambien los signos previstos (al quitar espacios, h y saltillos el texto debe ser idéntico al anterior).

## Estado (26-dic-2026)

- Publicado (`mybible-2026-12-28`): reglas 1 a 9 y los cinco préstamos de la regla 2.
- Pendiente: palabras chuj fuera de `posesivos.txt`.
- La fecha del módulo debe ser siempre posterior a la anterior: si dos versiones comparten fecha, MyBible puede no ofrecer la actualización.

## Publicar

1. Fecha nueva en `<date>` de `CHSM.xml`.
2. `python3 tools/zefania_to_mybible.py CHSM.xml CHSMI.SQLite3`, comprimir en `CHSMI.zip` y actualizar `CHSMI.registry.json` (`update_date` y `update_info`).
3. Subir `CHSM.xml` a `main` (publica el visor y la API) y crear el *release* `mybible-AAAA-MM-DD` con `CHSM.xml`, `CHSMI.SQLite3`, `CHSMI.zip`, `CHSMI.registry.json` y `CHSMI_cambios.csv`.
