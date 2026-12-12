#!/usr/bin/env python3
# Genera questions.json e index.html desde una única fuente de datos.
import json, random, pathlib
ROOT = pathlib.Path(__file__).parent

# Cada tupla: (categoría, dificultad, pregunta, respuesta_correcta, [3 distractores], dato, referencia)
Q = [
# --- 1 Nefi ---
("Personajes","fácil","¿Quién era el profeta que salió de Jerusalén con su familia al comienzo del Libro de Mormón?","Lehi",["Nefi","Jacob","Mosíah"],"Lehi predicó en Jerusalén y luego partió al desierto con su familia.","1 Nefi 1:4"),
("Historia del relato","fácil","¿Durante el reinado de qué rey de Judá comenzó el relato de Lehi?","Sedequías",["Salomón","David","Josías"],"El primer versículo sitúa el inicio en el primer año del reinado de Sedequías.","1 Nefi 1:4"),
("Personajes","fácil","¿Cómo se llamaba la esposa de Lehi?","Sariah",["Abish","Isabel","Sara"],"Sariah acompañó a Lehi y a sus hijos en el viaje por el desierto.","1 Nefi 5:1"),
("Personajes","fácil","¿Quién era el hijo mayor de Lehi?","Lamán",["Lemuel","Sam","Nefi"],"El orden de los cuatro hijos mayores era Lamán, Lemuel, Sam y Nefi.","1 Nefi 2:5"),
("Personajes","fácil","¿Cuál de los hijos de Lehi era el segundo en edad?","Lemuel",["Sam","Nefi","Jacob"],"Lemuel solía seguir a Lamán en sus murmuraciones contra Lehi y Nefi.","1 Nefi 2:5"),
("Personajes","media","¿Qué hijo de Lehi creyó en las palabras de Nefi y lo acompañó fielmente?","Sam",["Lamán","Lemuel","Ismael"],"Sam creyó en la visión y las palabras de Nefi.","1 Nefi 2:17"),
("Objetos y registros","fácil","¿Qué registro fueron a buscar los hijos de Lehi a la casa de Labán?","Las planchas de bronce",["Las planchas de oro","La Liahona","La espada de Labán"],"Lehi mandó a sus hijos de vuelta a Jerusalén por las planchas de bronce.","1 Nefi 3:3"),
("Personajes","fácil","¿Quién era el siervo de Labán que se unió a la familia de Lehi?","Zoram",["Amulek","Gedeón","Corianton"],"Zoram hizo juramento de acompañar a Nefi y su familia al desierto.","1 Nefi 4:35"),
("Objetos y registros","media","¿De qué material era la empuñadura de la espada de Labán?","Oro puro",["Plata","Bronce","Marfil"],"Nefi describe la empuñadura de oro puro y la hoja de acero finísimo.","1 Nefi 4:9"),
("Objetos y registros","media","¿Qué contenían las planchas de bronce además de la genealogía de Lehi?","Los cinco libros de Moisés",["El libro de Éter","Las palabras de Mormón","El sermón del rey Benjamín"],"Las planchas contenían los cinco libros de Moisés y un registro de los judíos.","1 Nefi 5:11"),
("Personajes","fácil","¿Con las hijas de qué hombre se casaron los hijos de Lehi?","Ismael",["Labán","Zoram","Benjamín"],"Ismael y su familia se unieron al grupo de Lehi en el desierto.","1 Nefi 7:1"),
("Profecías y enseñanzas","fácil","En el sueño de Lehi, ¿qué representaba el árbol cuyo fruto era blanco y deseable?","El amor de Dios",["La riqueza","El templo de Jerusalén","La ley de Moisés"],"Nefi aprendió que el árbol representaba el amor de Dios.","1 Nefi 11:21-22"),
("Objetos y registros","fácil","¿Cómo se llamaba la esfera o bola de bronce que guiaba a la familia de Lehi?","Liahona",["Urim y Tumim","Rameúmptom","Deseret"],"La Liahona tenía agujas que señalaban el camino por el desierto.","1 Nefi 16:10"),
("Historia del relato","media","¿Qué le sucedió al arco de Nefi mientras cazaba en el desierto?","Se rompió",["Se perdió en el río","Se lo robó Lamán","Se convirtió en espada"],"Nefi hizo un arco de madera y una flecha después de que se rompió su arco de acero.","1 Nefi 16:18"),
("Lugares","fácil","¿Cómo llamó la familia de Lehi al lugar junto al mar donde Nefi construyó el barco?","Abundancia",["Zarahemla","Cumorah","Manti"],"Llamaron Abundancia al lugar por su mucha fruta y miel silvestre.","1 Nefi 17:5"),
("Datos curiosos","media","Según 1 Nefi 18:25, ¿qué animales encontró la familia de Lehi en la tierra prometida, entre otros?","Caballos",["Elefantes","Camellos","Leones"],"El versículo menciona vacas, bueyes, asnos y caballos, entre otros animales.","1 Nefi 18:25"),
("Personajes","media","¿Qué dos hijos de Lehi nacieron durante el viaje por el desierto?","Jacob y José",["Lamán y Lemuel","Sam y Nefi","Helamán y Shiblón"],"Jacob y José nacieron en el desierto y fueron bendecidos por Lehi.","1 Nefi 18:7"),
("Objetos y registros","difícil","¿Cuántos juegos de planchas hizo Nefi según 1 Nefi 9?","Dos: unas mayores y unas menores",["Uno solo","Tres","Cuatro"],"Las planchas menores eran para el ministerio y las mayores para la historia de su pueblo.","1 Nefi 9:2-4"),
("Profecías y enseñanzas","media","¿Qué profeta del Antiguo Testamento cita extensamente Nefi en 2 Nefi?","Isaías",["Jeremías","Ezequiel","Daniel"],"Nefi incluyó muchos capítulos de Isaías para su pueblo.","2 Nefi 12:1"),
("Datos curiosos","media","Según 2 Nefi 33:3, ¿qué objeto menciona Nefi al hablar de orar por su pueblo?","Su almohada",["Su espada","Su arco","Su tienda"],"Nefi dice que su almohada se mojaba con lágrimas por su pueblo.","2 Nefi 33:3"),
("Profecías y enseñanzas","difícil","¿Cómo se conoce el pasaje de 2 Nefi 4:16-35, donde Nefi expresa su alma a Dios?","El salmo de Nefi",["La alegoría del olivo","El cántico de Lamán","La oración de Enós"],"Es una expresión poética y personal de Nefi tras la muerte de Lehi.","2 Nefi 4:16"),
("Personajes","fácil","¿Quién sucedió a Nefi como maestro y profeta de los nefitas?","Jacob",["Sam","Zoram","Enós"],"Jacob, hermano menor de Nefi, recibió las planchas menores.","Jacob 1:1-2"),
("Profecías y enseñanzas","difícil","En Jacob 5, ¿qué árbol usa Zenós en su alegoría sobre la casa de Israel?","Un olivo",["Una higuera","Una vid","Un cedro"],"La alegoría del olivo cultivado y el silvestre ocupa todo Jacob 5.","Jacob 5:3"),
("Personajes","media","¿Quién fue el hombre que negó a Cristo y pidió una señal a Jacob?","Sherem",["Korihor","Nehor","Amlicí"],"Sherem fue herido por el poder de Dios y confesó antes de morir.","Jacob 7:1"),
("Profecías y enseñanzas","fácil","¿Qué hizo Enós en el bosque antes de recibir el perdón de sus pecados?","Oró todo el día y toda la noche",["Ayunó cuarenta días","Construyó un altar de oro","Escribió en planchas"],"Enós clamó a Dios en poderosa oración por su alma.","Enós 1:4"),
("Historia del relato","difícil","¿Quién escribió el libro de Jarom?","Jarom, hijo de Enós",["Omni","Amalekí","Jacob"],"Jarom recibió las planchas de su padre Enós.","Jarom 1:1"),
("Datos curiosos","difícil","¿Cuántos versículos escribió Quemis en el libro de Omni?","Uno solo",["Dos","Cinco","Diez"],"Quemis escribió un solo versículo: Omni 1:9.","Omni 1:9"),
("Datos curiosos","difícil","¿Quién escribió los dos versículos Omni 1:10-11?","Abinadom",["Quemis","Amalekí","Jarom"],"Abinadom, hijo de Quemis, escribió dos versículos en Omni.","Omni 1:10-11"),
("Datos curiosos","media","¿Por qué Amalekí entregó las planchas al rey Benjamín?","Porque no tuvo hijos",["Porque perdió las planchas","Porque se mudó a Zarahemla","Porque Benjamín se las quitó"],"Amalekí dice que no tenía descendencia y entregó las planchas a Benjamín.","Omni 1:30"),
("Personajes","difícil","¿Quién descubrió al pueblo de Zarahemla y llegó a ser su rey?","Mosíah (el primero)",["Benjamín","Alma","Limhi"],"Mosíah huyó de la tierra de Nefi y descubrió al pueblo de Zarahemla.","Omni 1:14-15"),
# --- Mosíah ---
("Personajes","fácil","¿Quién era el padre del rey Benjamín?","Mosíah (el primero)",["Mosíah (el segundo)","Alma","Zeniff"],"Benjamín reinó después de su padre Mosíah en Zarahemla.","Omni 1:23"),
("Historia del relato","media","¿Quién escribió el breve libro Palabras de Mormón?","Mormón",["Moroni","Amalekí","Benjamín"],"Mormón explica allí cómo encontró las planchas menores de Nefi.","Palabras de Mormón 1:3"),
("Lugares","media","Cuando el rey Benjamín habló a su pueblo, ¿hacia dónde miraban las puertas de las tiendas?","Hacia el templo",["Hacia la torre","Hacia el río Sidón","Hacia el palacio"],"Cada familia puso su tienda con la puerta hacia el templo para oír al rey.","Mosíah 2:6"),
("Historia del relato","fácil","¿Desde dónde habló el rey Benjamín a la multitud reunida?","Desde una torre",["Desde un barco","Desde el techo del templo","Desde una montaña"],"Benjamín hizo construir una torre para que todos pudieran oírlo.","Mosíah 2:7"),
("Profecías y enseñanzas","media","Según el ángel que habló al rey Benjamín, ¿qué nombre llevaría la madre de Jesús?","María",["Isabel","Ana","Sara"],"El ángel anunció que Cristo nacería de María en Jerusalén.","Mosíah 3:8"),
("Profecías y enseñanzas","fácil","Según Mosíah 3:19, ¿qué debe hacerse el hombre natural para ser santo?","Despojarse del hombre natural y hacerse como un niño",["Acumular riquezas","Ser rey","Evitar a los pobres"],"El versículo habla de someterse al Santo Espíritu y hacerse como un niño.","Mosíah 3:19"),
("Personajes","fácil","¿Qué profeta predicó ante el inicuo rey Noé y fue quemado?","Abinadí",["Alma","Amulek","Samuel"],"Abinadí selló su testimonio con su muerte ante Noé y sus sacerdotes.","Mosíah 17:20"),
("Personajes","media","¿Qué sacerdote del rey Noé creyó a Abinadí y huyó?","Alma (el mayor)",["Amulón","Gedeón","Zeniff"],"Alma escribió las palabras de Abinadí y enseñó en secreto.","Mosíah 17:2"),
("Lugares","fácil","¿Dónde bautizó Alma a los que creyeron en las aguas llamadas de Mormón?","En las aguas de Mormón, en el bosque de Mormón",["En el río Sidón","En el mar","En Zarahemla"],"Helam fue el primero bautizado por Alma en esas aguas.","Mosíah 18:13-14"),
("Personajes","fácil","¿Quién fue el primer hombre bautizado por Alma en las aguas de Mormón?","Helam",["Amulek","Limhi","Gedeón"],"Alma bautizó a Helam y ambos salieron del agua regocijándose.","Mosíah 18:14"),
("Personajes","media","¿Quién era el hijo del rey Noé que reinó sobre su pueblo en cautiverio?","Limhi",["Zeniff","Amulón","Benjamín"],"Limhi pagaba tributo a los lamanitas mientras buscaba liberación.","Mosíah 19:16"),
("Personajes","difícil","¿Quién intentó matar al rey Noé y luego le perdonó la vida por la llegada de los lamanitas?","Gedeón",["Amulón","Alma","Limhi"],"Gedeón persiguió a Noé hasta la torre, pero se detuvo al ver a los lamanitas.","Mosíah 19:4-6"),
("Personajes","difícil","¿Quién era el líder de los sacerdotes inicuos del rey Noé que luego oprimió al pueblo de Alma?","Amulón",["Nehor","Korihor","Sherem"],"Amulón y los demás sacerdotes se unieron a los lamanitas.","Mosíah 23:32"),
("Historia del relato","media","¿Quién encabezó la expedición nefita que volvió a la tierra de Nefi (Lehi-Nefi)?","Zeniff",["Limhi","Alma","Ammon"],"Zeniff negoció con el rey lamanita y colonizó la tierra de Lehi-Nefi.","Mosíah 9:1"),
("Personajes","difícil","¿Quién fue el Ammon que encontró al pueblo de Limhi (no el hijo de Mosíah)?","Un descendiente de Zarahemla enviado por Mosíah",["El hijo de Mosíah","Un sacerdote de Noé","El padre de Lamoni"],"Este Ammon guio al pueblo de Limhi de vuelta a Zarahemla.","Mosíah 7:3"),
("Personajes","fácil","¿Cuáles eran los cuatro hijos del rey Mosíah (el segundo)?","Ammon, Aarón, Omner e Himni",["Lamán, Lemuel, Sam y Nefi","Helamán, Shiblón y Coriantón","Nefi, Lehi, Jacob y José"],"Los cuatro renunciaron al reino para predicar a los lamanitas.","Mosíah 27:34"),
("Historia del relato","fácil","¿Qué le sucedió a Alma, hijo, y a los hijos de Mosíah mientras perseguían a la iglesia?","Un ángel se les apareció y Alma quedó mudo e inconsciente",["Un terremoto destruyó Zarahemla","Fueron encarcelados por Noé","Se perdieron en el desierto"],"Alma estuvo dos días y dos noches sin poder hablar ni moverse.","Mosíah 27:19"),
("Objetos y registros","difícil","¿Cuántas planchas contenía el registro jaredita que tradujo el rey Mosíah?","Veinticuatro planchas de oro",["Dos planchas","Doce planchas","Cien planchas"],"El pueblo de Limhi encontró veinticuatro planchas de oro con grabados.","Mosíah 28:11"),
("Objetos y registros","media","¿A quién entregó el rey Mosíah las planchas y los intérpretes antes de morir?","A Alma, hijo",["A Amulek","A Pahorán","A Helamán"],"Mosíah le encargó a Alma guardar los registros sagrados.","Mosíah 28:20"),
("Historia del relato","media","¿Qué sistema de gobierno estableció Mosíah en lugar de reyes?","El gobierno de los jueces",["Una monarquía hereditaria","Un consejo de sacerdotes de Noé","El gobierno de los lamanitas"],"El pueblo eligió jueces para juzgar según la ley.","Mosíah 29:11"),
# --- Alma (primera parte) ---
("Personajes","fácil","¿Quién fue el primer juez superior de los nefitas?","Alma, hijo",["Nefihah","Pahorán","Moroni"],"Alma, hijo, fue a la vez juez superior y sumo sacerdote.","Alma 1:14"),
("Personajes","media","¿Quién introdujo la superchería sacerdotal y mató a Gedeón con una espada?","Nehor",["Korihor","Amlicí","Sherem"],"Nehor fue condenado a muerte por el asesinato de Gedeón.","Alma 1:9"),
("Personajes","media","¿Quién quiso ser rey y se rebeló contra los jueces en Alma 2?","Amlicí",["Amalickíah","Ammorón","Gadiantón"],"Los amlicitas se marcaron la frente de rojo y se unieron a los lamanitas.","Alma 2:11"),
("Historia del relato","difícil","¿A quién entregó Alma el asiento judicial para dedicarse a predicar?","A Nefihah",["A Pahorán","A Amulek","A Helamán"],"Alma dejó el juicio a Nefihah y salió a predicar la palabra.","Alma 4:16-18"),
("Personajes","fácil","¿Quién fue el compañero de Alma en Ammoníah, un hombre rico que lo hospedó?","Amulek",["Zeezrom","Korihor","Ammon"],"Un ángel mandó a Amulek recibir a Alma en su casa.","Alma 8:20"),
("Lugares","media","¿En qué ciudad Alma y Amulek fueron encarcelados y liberados por un terremoto?","Ammoníah",["Zarahemla","Manti","Jersón"],"Las paredes de la prisión cayeron y mataron a sus captores.","Alma 14:27"),
("Personajes","difícil","¿Quién era el abogado de Ammoníah que ofreció a Amulek seis ontíes de plata?","Zeezrom",["Korihor","Nehor","Seantum"],"Zeezrom luego se arrepintió y fue sanado por Alma.","Alma 11:22"),
("Personajes","fácil","¿Qué hijo de Mosíah defendió los rebaños del rey Lamoni cortando brazos?","Ammon",["Aarón","Omner","Himni"],"Ammon cortó los brazos de los ladrones que dispersaban los rebaños.","Alma 17:37"),
("Personajes","fácil","¿Cómo se llamaba el rey lamanita convertido por Ammon?","Lamoni",["Anti-Nefi-Lehi","Lamán","Ammorón"],"Lamoni y su casa fueron convertidos al Señor.","Alma 19:35"),
("Personajes","media","¿Qué sierva de la reina de Lamoni, convertida años antes, levantó a la reina de su trance?","Abish",["Sariah","Isabel","María"],"Abish corrió de casa en casa anunciando lo que había visto.","Alma 19:16"),
("Personajes","media","¿Cómo se llamaba el padre de Lamoni, rey de toda la tierra lamanita?","No se da su nombre en el relato",["Lamán","Noé","Zeniff"],"El texto no da el nombre del padre de Lamoni; Anti-Nefi-Lehi fue su hijo y sucesor.","Alma 20:8"),
("Historia del relato","fácil","¿Qué hicieron los lamanitas convertidos, los anti-nefi-lehitas, con sus armas de guerra?","Las enterraron en la tierra",["Las vendieron a los nefitas","Las arrojaron al río Sidón","Las guardaron en el templo"],"Hicieron convenio de no volver a derramar sangre.","Alma 24:17"),
("Lugares","media","¿Qué tierra dieron los nefitas a los anti-nefi-lehitas para vivir protegidos?","Jersón",["Manti","Abundancia","Cumorah"],"Los nefitas pusieron sus ejércitos entre Jersón y los lamanitas.","Alma 27:22"),
("Personajes","fácil","¿Quién fue el anticristo que predicó que no habría Cristo y quedó mudo?","Korihor",["Nehor","Sherem","Zeezrom"],"Korihor pidió una señal y fue herido con mudez.","Alma 30:49"),
("Lugares","difícil","¿Cómo se llamaba el púlpito alto desde donde oraban los zoramitas?","Rameúmptom",["Liahona","Deseret","Cumorah"],"Desde el Rameúmptom repetían la misma oración una vez por semana.","Alma 31:13"),
("Profecías y enseñanzas","fácil","En Alma 32, ¿con qué compara Alma la palabra de Dios que crece en el corazón?","Con una semilla",["Con una espada","Con una torre","Con un barco"],"Si la semilla es buena, brotará y crecerá hasta ser un árbol.","Alma 32:28"),
("Profecías y enseñanzas","media","¿A qué hijo contó Alma su conversión y la aparición del ángel en Alma 36?","Helamán",["Shiblón","Coriantón","Ammon"],"Alma 36 es el consejo de Alma a su hijo mayor, Helamán.","Alma 36:1"),
("Personajes","media","¿Qué hijo de Alma abandonó el ministerio para ir tras la ramera Isabel?","Coriantón",["Helamán","Shiblón","Omner"],"Alma lo reprendió y le enseñó sobre la resurrección y la justicia.","Alma 39:3"),
("Objetos y registros","media","¿A qué hijo entregó Alma las planchas y los objetos sagrados en Alma 37?","Helamán",["Shiblón","Coriantón","Amulek"],"Alma le encargó guardar las planchas y la Liahona.","Alma 37:1"),
("Objetos y registros","difícil","Según Alma 37, ¿qué objeto acompañaba a las planchas como director para Lehi?","La Liahona, la esfera o director",["La espada de Labán","El Rameúmptom","Las planchas de bronce solamente"],"Alma explicó a Helamán el funcionamiento de la Liahona.","Alma 37:38"),
("Guerras","fácil","¿Quién era el capitán en jefe de los ejércitos nefitas en tiempos de Alma?","Moroni (el capitán)",["Teáncum","Helamán","Pahorán"],"Moroni fortaleció las ciudades nefitas con fortificaciones.","Alma 43:16"),
("Guerras","fácil","¿Qué hizo el capitán Moroni para crear el estandarte de la libertad?","Rasgó su manto y escribió en él",["Fundió una espada de oro","Pintó una bandera de lino nuevo","Grabó una plancha de bronce"],"Escribió en el manto rasgado en memoria de Dios, la libertad y la paz.","Alma 46:12"),
("Guerras","difícil","¿Quién era el líder lamanita que envenenó al rey lamanita para usurpar el trono?","Amalickíah",["Ammorón","Zerahemnah","Coriántumr"],"Amalickíah hizo envenenar al rey poco a poco por medio de un siervo.","Alma 47:18"),
("Guerras","difícil","¿Quién mató a Amalickíah con un venablo en su tienda?","Teáncum",["Moroni","Helamán","Lehi"],"Teáncum entró de noche en el campamento lamanita y lo hirió en el corazón.","Alma 51:34"),
("Personajes","media","¿Quién sucedió a Nefihah como juez superior y recibió la carta severa de Moroni?","Pahorán",["Cezoram","Laconeo","Helamán"],"Pahorán explicó a Moroni que los realistas lo habían expulsado de Zarahemla.","Alma 50:39"),
("Guerras","fácil","¿Cuántos jóvenes guerreros anti-nefi-lehitas marcharon con Helamán al principio?","Dos mil",["Quinientos","Diez mil","Cien"],"Eran los hijos de los anti-nefi-lehitas que no habían hecho el convenio.","Alma 53:22"),
("Guerras","fácil","Según Alma 56, ¿qué les habían enseñado sus madres a los jóvenes guerreros?","Que si no dudaban, Dios los libraría",["Que nunca debían orar","Que debían huir siempre","Que las armas eran sagradas"],"Helamán los llamó hijos valientes por la fe de sus madres.","Alma 56:47"),
("Números y fechas","difícil","¿Cuántos jóvenes guerreros eran en total tras sumarse sesenta más en Alma 57?","Dos mil sesenta",["Dos mil","Dos mil cien","Mil novecientos cuarenta"],"Sesenta hijos de los ammonitas se unieron a los dos mil.","Alma 57:25"),
("Guerras","media","¿Qué ciudad recuperaron Moroni y Pahorán de los realistas en Alma 62?","Zarahemla",["Manti","Jersón","Abundancia"],"Marcharon juntos y vencieron a los realistas de Pachus.","Alma 62:6"),
("Números y fechas","difícil","¿En qué año del gobierno de los jueces murió el capitán Moroni?","En el año treinta y seis",["En el año diez","En el año cincuenta","En el año uno"],"Moroni murió en el año treinta y seis del gobierno de los jueces.","Alma 62:43"),
("Historia del relato","media","¿Quién tomó posesión de las planchas y objetos sagrados tras la muerte de Helamán?","Su hermano Shiblón",["Coriantón","Moroni","Pahorán"],"Shiblón tomó posesión de los objetos sagrados que Helamán había guardado.","Alma 63:1"),
("Datos curiosos","difícil","Según Alma 63, ¿qué pasó con los que zarparon en los barcos de Hagoth hacia el norte?","Nunca más se supo de ellos",["Fundaron Zarahemla","Volvieron al año siguiente","Llegaron a Jerusalén"],"El registro dice que nunca se oyó más de los que zarparon; no consta que Hagoth mismo haya zarpado.","Alma 63:8"),
("Personajes","difícil","¿Quién era el hijo de Helamán que recibió las planchas de Shiblón?","Helamán (el segundo)",["Nefi","Lehi","Cezoram"],"Helamán, hijo de Helamán, guardó los registros y llegó a juez superior.","Alma 63:11"),
# --- Helamán ---
("Personajes","difícil","¿Quién asesinó a Pahorán, hijo de Pahorán, en el asiento judicial?","Kishkumen",["Gadiantón","Seantum","Cezoram"],"Kishkumen lo apuñaló disfrazado y huyó entre la multitud.","Helamán 1:9"),
("Personajes","difícil","¿Quién fundó la banda secreta de ladrones en tiempos de Helamán?","Gadiantón",["Kishkumen","Korihor","Amalickíah"],"Gadiantón organizó la combinación secreta que llevó el nombre de ladrones de Gadiantón.","Helamán 2:4"),
("Historia del relato","media","¿A quién entregó Nefi, hijo de Helamán, el asiento judicial para dedicarse a predicar?","A Cezoram",["A Pahorán","A Laconeo","A Seantum"],"Nefi y su hermano Lehi salieron a predicar entre nefitas y lamanitas.","Helamán 5:1-4"),
("Personajes","media","¿Cómo se llamaba el hermano de Nefi, hijo de Helamán, que predicó con él?","Lehi",["Jacob","Shiblón","Ammon"],"Nefi y Lehi fueron encarcelados juntos entre los lamanitas.","Helamán 5:4"),
("Historia del relato","media","En la prisión de Nefi y Lehi, ¿qué rodeó a los lamanitas que escuchaban la voz?","Una nube de tinieblas y luego fuego",["Una tormenta de nieve","Un río crecido","Un ejército nefita"],"Una voz suave penetrante les habló desde la nube de tinieblas.","Helamán 5:27-30"),
("Personajes","difícil","¿Quién vio los rostros de Nefi y Lehi resplandecer como ángeles en la prisión?","Aminadab",["Seantum","Cezoram","Gadiantón"],"Aminadab, nefita disidente, explicó a los demás lo que veían.","Helamán 5:39"),
("Profecías y enseñanzas","media","¿Qué poder dio el Señor a Nefi, hijo de Helamán, en Helamán 10?","El poder de sellar en la tierra y en el cielo",["El poder de traducir sin intérpretes","El poder de mandar ejércitos","El poder de no morir nunca"],"El Señor le dio poder para sellar y desatar según su palabra.","Helamán 10:7"),
("Historia del relato","difícil","¿Qué pidió Nefi, hijo de Helamán, para que el pueblo se arrepintiera en Helamán 11?","Una hambruna en lugar de guerra",["Un terremoto","Una inundación","Fuego del cielo sobre Zarahemla"],"Nefi pidió hambre para humillar al pueblo y que se arrepintiera.","Helamán 11:4"),
("Personajes","fácil","¿Qué profeta lamanita predicó desde la muralla de Zarahemla?","Samuel",["Abinadí","Alma","Amulek"],"Samuel el lamanita anunció las señales del nacimiento y muerte de Cristo.","Helamán 13:2"),
("Profecías y enseñanzas","fácil","Según Samuel, ¿cuántos años faltaban para el nacimiento de Cristo?","Cinco años",["Un año","Diez años","Veinte años"],"Samuel profetizó la señal de la noche sin tinieblas en cinco años.","Helamán 14:2"),
("Profecías y enseñanzas","fácil","¿Qué señal anunció Samuel para la muerte de Cristo?","Tres días de tinieblas",["Una noche sin tinieblas","Una estrella nueva","Un cometa"],"Samuel anunció tinieblas, truenos y terremotos en la muerte de Cristo.","Helamán 14:20"),
# --- 3 y 4 Nefi ---
("Personajes","difícil","¿Quién era el juez superior que recibió la carta amenazante de Giddianhi, líder de los ladrones?","Laconeo",["Cezoram","Pahorán","Nefihah"],"Laconeo reunió al pueblo en Zarahemla y Abundancia para defenderse.","3 Nefi 3:1"),
("Historia del relato","fácil","¿Qué señal del nacimiento de Cristo se cumplió en 3 Nefi 1?","Una noche sin tinieblas, como si fuera de día",["Tres días de tinieblas","Un terremoto en Zarahemla","Una estrella sobre Cumorah"],"El sol se puso pero no hubo oscuridad en la noche del nacimiento.","3 Nefi 1:15"),
("Lugares","fácil","¿Junto a qué templo estaba reunida la multitud cuando Cristo descendió?","El templo en la tierra de Abundancia",["El templo de Zarahemla","El templo de Jerusalén","El templo de Manti"],"La multitud oyó la voz del Padre y vio descender a Jesucristo.","3 Nefi 11:1"),
("Historia del relato","fácil","¿Cuántos discípulos escogió Cristo entre los nefitas?","Doce",["Siete","Tres","Setenta"],"Cristo dio a los doce autoridad para bautizar y ministrar.","3 Nefi 12:1"),
("Profecías y enseñanzas","fácil","¿Qué enseñanza de Cristo en 3 Nefi 12 se parece al Sermón del Monte?","Las bienaventuranzas",["La alegoría del olivo","El salmo de Nefi","La parábola de la semilla"],"Cristo enseñó: bienaventurados los pobres de espíritu que vienen a mí.","3 Nefi 12:3"),
("Historia del relato","media","¿Qué hizo Cristo con los enfermos y afligidos que le trajeron en 3 Nefi 17?","Los sanó a todos",["Los envió a Zarahemla","Les pidió esperar un año","Solo sanó a los niños"],"Sanó a cojos, ciegos y a todos los que le trajeron.","3 Nefi 17:9"),
("Datos curiosos","media","¿Qué rodeó a los niños pequeños cuando Cristo los bendijo en 3 Nefi 17?","Fuego, y ángeles descendieron entre ellos",["Una nube de tinieblas","Un río de agua","Palomas blancas solamente"],"Los niños fueron rodeados de fuego y ministrados por ángeles.","3 Nefi 17:24"),
("Profecías y enseñanzas","fácil","¿Qué instituyó Cristo entre los nefitas en 3 Nefi 18?","La Santa Cena con pan y vino",["El gobierno de jueces","La ley de Moisés de nuevo","El bautismo de niños"],"Cristo partió el pan y dio el vino a sus discípulos y a la multitud.","3 Nefi 18:1-5"),
("Personajes","fácil","¿Qué desearon tres de los discípulos nefitas en 3 Nefi 28?","Permanecer en la tierra hasta la venida de Cristo",["Morir de inmediato","Ser reyes","Volver a Jerusalén"],"Los tres nefitas recibieron el deseo de no gustar la muerte.","3 Nefi 28:7-9"),
("Historia del relato","media","Después de la visita de Cristo, ¿cuánto tiempo vivió el pueblo en paz y unidad según 4 Nefi?","Casi doscientos años",["Diez años","Cincuenta años","Mil años"],"No hubo contiendas y todos fueron uno, hijos de Cristo.","4 Nefi 1:22"),
("Personajes","difícil","¿Quién escribió en las planchas después de Nefi, hijo de Nefi, en 4 Nefi?","Amós (hijo de Nefi)",["Ammarón","Mormón","Moroni"],"Amós guardó el registro por ochenta y cuatro años.","4 Nefi 1:19"),
("Personajes","difícil","¿Quién escondió los registros sagrados y se lo contó al joven Mormón?","Ammarón",["Amós","Moroni","Helamán"],"Ammarón escondió los registros para el Señor en el cerro Shim.","4 Nefi 1:48"),
# --- Mormón ---
("Números y fechas","media","¿A qué edad le habló Ammarón a Mormón sobre los registros escondidos?","A los diez años",["A los dieciséis años","A los veinticuatro años","A los treinta años"],"Ammarón le dijo que a los veinticuatro años fuera por las planchas de Nefi.","Mormón 1:2-3"),
("Números y fechas","media","¿A qué edad debía Mormón ir al cerro Shim por las planchas de Nefi?","A los veinticuatro años",["A los diez años","A los dieciséis años","A los cuarenta años"],"Debía tomar las planchas de Nefi y seguir escribiendo en ellas.","Mormón 1:3"),
("Guerras","media","¿A qué edad fue nombrado Mormón líder de los ejércitos nefitas?","A los dieciséis años",["A los diez años","A los veinticinco años","A los cuarenta años"],"El pueblo lo escogió como líder por su estatura y capacidad.","Mormón 2:1"),
("Lugares","fácil","¿Junto a qué cerro fue la batalla final de los nefitas?","Cumorah",["Shim","Antipas","Riplah"],"Mormón reunió a su pueblo en la tierra de Cumorah.","Mormón 6:2"),
("Objetos y registros","media","¿Qué hizo Mormón con los registros sagrados antes de la batalla de Cumorah?","Los escondió en el cerro Cumorah, excepto unas pocas planchas para Moroni",["Los quemó","Se los dio a los lamanitas","Los envió a Zarahemla"],"Mormón escondió todos los registros salvo los que entregó a su hijo Moroni.","Mormón 6:6"),
("Números y fechas","difícil","Sumando los grupos de diez mil que enumera Mormón en Cumorah, ¿cuántos nefitas cayeron en total?","Doscientos treinta mil",["Veintitrés mil","Dos mil trescientos","Un millón"],"Mormón enumera veintitrés grupos de diez mil caídos en Cumorah.","Mormón 6:10-15"),
("Personajes","fácil","¿Quién era el hijo de Mormón que terminó el registro?","Moroni",["Ammarón","Amós","Éter"],"Moroni escribió los últimos capítulos y selló las planchas.","Mormón 8:1"),
("Profecías y enseñanzas","media","En Moroni 7, ¿qué tres virtudes enseña Mormón que permanecen?","Fe, esperanza y caridad",["Riqueza, poder y honor","Ley, sacrificio y templo","Guerra, paz y victoria"],"La caridad es el amor puro de Cristo y nunca deja de ser.","Moroni 7:47"),
# --- Éter ---
("Personajes","fácil","¿Qué profeta jaredita escribió el registro que Moroni compendió en el libro de Éter?","Éter",["Coriántumr","Shiz","Jared"],"Éter advirtió a Coriantumr y vio la destrucción de su pueblo.","Éter 1:6"),
("Personajes","media","¿Cómo se refiere el Libro de Mormón al hermano de Jared?","Solo como el hermano de Jared, sin dar su nombre",["Como Mahonri","Como Moriancumer","Como Jared el menor"],"El texto nunca da el nombre personal del hermano de Jared.","Éter 1:34"),
("Números y fechas","media","¿Cuántas piedras fundió el hermano de Jared para iluminar las barcas?","Dieciséis",["Ocho","Doce","Veinticuatro"],"Fundió dieciséis piedras pequeñas, blancas y transparentes.","Éter 3:1"),
("Números y fechas","media","¿Cuántas barcas construyeron los jareditas para cruzar las aguas?","Ocho",["Una","Tres","Dieciséis"],"Prepararon ocho barcas según las instrucciones del Señor.","Éter 2:16"),
("Objetos y registros","difícil","¿Cómo se llamaba la abeja en el idioma jaredita según Éter 2:3?","Deseret",["Liahona","Rameúmptom","Cumorah"],"Llevaron enjambres de abejas, a las que llamaban deseret.","Éter 2:3"),
("Personajes","media","¿Qué rey jaredita fue descubierto por el pueblo de Zarahemla tras la destrucción de su pueblo?","Coriántumr",["Shiz","Éter","Jared"],"Coriántumr vivió nueve lunas con el pueblo de Zarahemla.","Omni 1:21"),
("Guerras","difícil","¿Contra quién luchó Coriantumr en la batalla final jaredita?","Shiz",["Gadiantón","Amalickíah","Teáncum"],"Ambos ejércitos se destruyeron casi por completo.","Éter 15:15"),
("Historia del relato","difícil","¿Dónde se escondió Éter para presenciar la destrucción de su pueblo?","En la cavidad de una roca",["En una torre","En un barco","En el templo"],"Desde la roca, Éter vio de noche lo que sucedía al pueblo.","Éter 13:13"),
("Profecías y enseñanzas","fácil","Según Éter 12:27, ¿qué hace el Señor con las cosas débiles de quienes se humillan?","Las hace fuertes para ellos",["Las esconde para siempre","Las convierte en riquezas","Las quita sin enseñar"],"El Señor da debilidad para que los hombres sean humildes.","Éter 12:27"),
# --- Moroni ---
("Números y fechas","difícil","¿En qué año, según Moroni 10:1, escribió Moroni sus últimas palabras?","En el año 420 desde la venida de Cristo",["En el año 34","En el año 200","En el año 600"],"Moroni selló el registro más de cuatro siglos después de Cristo.","Moroni 10:1"),
("Profecías y enseñanzas","media","¿Qué contienen los capítulos 4 y 5 de Moroni?","Las oraciones sacramentales del pan y del vino",["La historia de los jareditas","El sermón del rey Benjamín","La alegoría del olivo"],"Moroni registró la manera de administrar la Santa Cena.","Moroni 4:1"),
("Profecías y enseñanzas","media","¿Qué tema trata la carta de Mormón a Moroni en Moroni 8?","Que el bautismo de niños pequeños es una burla solemne ante Dios",["La construcción de barcos","La guerra contra los lamanitas","La traducción de planchas"],"Mormón enseña que los niños pequeños están vivos en Cristo.","Moroni 8:9"),
("Profecías y enseñanzas","fácil","Según Moroni 10:4-5, ¿por qué poder se puede conocer la verdad de todas las cosas?","Por el poder del Espíritu Santo",["Por la riqueza","Por los reyes","Por la espada"],"Moroni exhorta a preguntar a Dios con corazón sincero e intención real.","Moroni 10:4-5"),
# --- Cierre: cobertura y datos pedidos ---
("Datos curiosos","difícil","¿Cuántos personajes llamados Lehi aparecen en el Libro de Mormón?","Tres: el profeta, el hijo de Helamán y un comandante nefita",["Uno solo","Dos","Cinco"],"Además del profeta Lehi están Lehi, hijo de Helamán, y Lehi, capitán nefita junto a Teáncum.","Helamán 5:4; Alma 49:16"),
("Lugares","media","¿Cómo llamó Lehi al río que desembocaba en el Mar Rojo, por su hijo mayor?","Río Lamán",["Río Sidón","Río Lemuel","Río Nefi"],"Lehi llamó al valle Lemuel y al río, Lamán.","1 Nefi 2:8-10"),
("Lugares","difícil","¿En qué lugar murió y fue enterrado Ismael durante el viaje por el desierto?","En el lugar llamado Nahom",["En Abundancia","En Zarahemla","En Cumorah"],"Las hijas de Ismael lloraron su muerte en Nahom.","1 Nefi 16:34"),
("Números y fechas","media","Según la profecía de Lehi, ¿cuántos años después de su salida de Jerusalén vendría el Mesías?","Seiscientos años",["Cien años","Mil años","Treinta años"],"Lehi profetizó que el Mesías vendría seiscientos años después de que él salió de Jerusalén.","1 Nefi 10:4"),
("Números y fechas","difícil","¿Cuántos años pasó la familia de Lehi en el desierto antes de llegar a Abundancia?","Ocho años",["Dos años","Veinte años","Cuarenta años"],"Nefi dice que estuvieron ocho años en el desierto.","1 Nefi 17:4"),
("Objetos y registros","difícil","¿Qué objetos usaba Mosíah para traducir registros antiguos, llamados intérpretes?","Dos piedras engastadas en arcos, el Urim y Tumim",["La Liahona","La espada de Labán","El Rameúmptom"],"Ammon explicó a Limhi que Mosíah tenía los intérpretes para traducir.","Mosíah 8:13"),
("Objetos y registros","difícil","¿Qué objeto entregó Benjamín a Mosíah junto con las planchas, según Mosíah 1:16?","La espada de Labán",["La Liahona solamente","El arco de Nefi","Las piedras jareditas"],"Benjamín entregó a Mosíah los registros, la espada de Labán y la esfera.","Mosíah 1:16"),
("Lugares","fácil","¿Cuál era la capital nefita en tiempos de Alma y los jueces?","Zarahemla",["Abundancia","Manti","Jersón"],"Zarahemla era el centro del gobierno de los jueces.","Alma 2:15"),
("Lugares","media","¿Qué río cruzaban los ejércitos nefitas y lamanitas cerca de Zarahemla?","El río Sidón",["El río Lamán","El río Jordán","El río Nilo"],"Muchas batallas ocurrieron a orillas del Sidón.","Alma 2:15"),
("Guerras","difícil","En la batalla contra Zerahemnah, ¿qué le cortó un soldado de Moroni a Zerahemnah?","El cuero cabelludo, que levantó en la punta de su espada",["La mano derecha","La barba","La capa"],"El soldado levantó el cuero cabelludo como señal de convenio.","Alma 44:12-14"),
("Guerras","media","¿Qué ciudad fortificada rechazó el ataque de Amalickíah en Alma 49 porque sus defensas eran fuertes?","La ciudad de Noé",["Zarahemla","Ammoníah","Jersón"],"Amalickíah se enfureció al ver que Noé estaba fuertemente fortificada.","Alma 49:13"),
("Profecías y enseñanzas","difícil","¿Qué capítulo de Isaías citó Abinadí ante los sacerdotes de Noé sobre el siervo sufriente?","Isaías 53",["Isaías 2","Isaías 40","Isaías 61"],"Abinadí citó: herido fue por nuestras transgresiones.","Mosíah 14:5"),
("Profecías y enseñanzas","difícil","¿A qué hijo enseñó Alma sobre la resurrección y el estado del alma entre la muerte y la resurrección?","Coriantón",["Helamán","Shiblón","Ammon"],"Alma 40 responde las preocupaciones de Coriantón sobre la resurrección.","Alma 40:1"),
("Datos curiosos","media","¿Cuántos libros componen el Libro de Mormón, de 1 Nefi a Moroni?","Quince",["Doce","Veinte","Sesenta y seis"],"Son quince libros: de 1 Nefi, 2 Nefi y Jacob hasta Éter y Moroni.","1 Nefi 1:1"),
("Datos curiosos","difícil","¿Cuál es el libro más corto del Libro de Mormón por número de versículos?","Jarom, con quince versículos",["Enós","Omni","Palabras de Mormón"],"Jarom tiene un solo capítulo de quince versículos.","Jarom 1:15"),
("Datos curiosos","media","¿Cuál es el libro más largo del Libro de Mormón por número de capítulos?","Alma, con sesenta y tres capítulos",["Mosíah","3 Nefi","1 Nefi"],"Alma abarca desde el primer juez hasta los barcos de Hagoth.","Alma 63:17"),
("Historia del relato","difícil","¿Qué hizo Mormón con las planchas mayores de Nefi al compendiar la historia nefita?","Hizo un compendio o resumen de ellas",["Las tradujo al egipcio","Las enterró sin leerlas","Se las entregó a los lamanitas"],"Mormón compendió las planchas mayores y añadió las planchas menores completas.","Palabras de Mormón 1:3-6"),
("Guerras","difícil","¿Quién fue el capitán en jefe nefita, profeta y revelador, que defendió al pueblo contra los ladrones de Gadiantón en 3 Nefi 3?","Gidgiddoni",["Laconeo","Moroni","Teáncum"],"Gidgiddoni mandó reunir al pueblo y no salir a atacar a los ladrones, sino esperarlos.","3 Nefi 3:19"),
("Lugares","difícil","¿En qué cerro escondió Ammarón los registros sagrados?","En el cerro Shim",["En el cerro Cumorah","En el cerro Antipas","En el cerro Riplah"],"Mormón debía ir al cerro Shim a los veinticuatro años.","Mormón 1:3"),
("Objetos y registros","media","¿Qué dejó de funcionar cuando Lamán y Lemuel ataron a Nefi en el barco?","La Liahona, la brújula o director",["La espada de Labán","Las planchas de bronce","El arco de Nefi"],"Al atar a Nefi, la brújula dejó de funcionar y vino una gran tormenta.","1 Nefi 18:12"),
("Números y fechas","difícil","¿Cuántos años reinó el rey Mosíah (el segundo) antes de morir, según Mosíah 29:46?","Treinta y tres años",["Diez años","Cincuenta años","Tres años"],"Mosíah murió en el año treinta y tres de su reinado, a los sesenta y tres años.","Mosíah 29:46"),
("Guerras","difícil","¿Qué construía el capitán Moroni alrededor de las ciudades nefitas para defenderlas?","Fosos, terraplenes de tierra y empalizadas de madera",["Murallas de oro","Torres de marfil","Canales de agua salada"],"Moroni fortificó las ciudades con terraplenes y estacas.","Alma 50:2"),
("Profecías y enseñanzas","fácil","Según el rey Benjamín, ¿en qué nombre se da la salvación a los hijos de los hombres?","En el nombre de Cristo, el Señor Omnipotente",["En el nombre de Moisés","En el nombre de Lehi","En el nombre del rey"],"No hay otro nombre dado por el cual venga la salvación.","Mosíah 3:17"),
]

def build_questions():
    rng = random.Random(20261212)
    out = []
    for i, (cat, diff, q, correct, distractors, fact, ref) in enumerate(Q, 1):
        options = distractors + [correct]
        rng.shuffle(options)
        out.append({
            "id": i, "pregunta": q, "opciones": options,
            "respuesta": options.index(correct), "dificultad": diff,
            "categoria": cat, "dato": fact, "referencia": ref,
        })
    return out

HTML = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Trivia del Libro de Mormón — 150 preguntas</title>
<meta name="description" content="Trivia en español del Libro de Mormón: 150 preguntas con dato explicativo y referencia exacta.">
<style>
:root{--bg:#f6efe3;--card:#fffdf7;--ink:#2b2118;--muted:#6f5f4c;--gold:#b8860b;--gold2:#d4a017;--accent:#14532d;--bad:#b91c1c;--good:#15803d;--line:#e5d9bd}
*{box-sizing:border-box}body{margin:0;font-family:Georgia,'Times New Roman',serif;background:radial-gradient(1200px 500px at 50% -100px,#f3dfae,var(--bg));color:var(--ink)}
.wrap{max-width:860px;margin:0 auto;padding:20px 16px 48px}
header{text-align:center;padding:18px 0 6px}h1{font-size:clamp(1.7rem,5vw,2.6rem);margin:.2em 0;color:#4a3205}
.sub{color:var(--muted);margin:.2em 0 1em}
.art{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:10px 0 18px}
.art figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:8px 10px;width:150px}
.art figcaption{font-size:.78rem;color:var(--muted);text-align:center;margin-top:4px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px;box-shadow:0 8px 24px rgba(90,60,0,.10)}
label{display:block;font-weight:bold;margin:14px 0 6px}
select,button{font:inherit}
select{width:100%;padding:12px;border-radius:10px;border:1px solid var(--line);background:#fff}
.btn{display:inline-block;background:var(--accent);color:#fff;border:0;border-radius:12px;padding:13px 22px;cursor:pointer;font-weight:bold;margin-top:18px}
.btn:hover{filter:brightness(1.12)}.btn.alt{background:#fff;color:var(--accent);border:2px solid var(--accent)}
.meta{display:flex;gap:14px;flex-wrap:wrap;color:var(--muted);font-size:.95rem;margin-bottom:8px}
.bar{height:10px;background:#eadfc2;border-radius:99px;overflow:hidden;margin:10px 0 16px}
.bar i{display:block;height:100%;background:linear-gradient(90deg,var(--gold),var(--gold2));width:0;transition:width .3s}
.tag{display:inline-block;background:#f3e5bd;border-radius:99px;padding:2px 10px;font-size:.82rem;margin-right:6px}
.q{font-size:clamp(1.15rem,3.4vw,1.45rem);line-height:1.45;margin:.4em 0 1em}
.opt{display:block;width:100%;text-align:left;background:#fff;border:2px solid var(--line);border-radius:12px;padding:14px 16px;margin:10px 0;cursor:pointer}
.opt:hover{border-color:var(--gold2)}.opt:disabled{cursor:default;opacity:1}
.opt.ok{border-color:var(--good);background:#eaf7ee}.opt.no{border-color:var(--bad);background:#fdecec}
.feedback{border-radius:12px;padding:14px 16px;margin-top:14px;line-height:1.5}
.feedback.ok{background:#eaf7ee;border:1px solid #bfe6cb}.feedback.no{background:#fdecec;border:1px solid #f5c6c6}
.ref{color:var(--muted);font-style:italic}
.hidden{display:none}.big{font-size:2.2rem;font-weight:bold;color:#4a3205}
.review div{border-top:1px solid var(--line);padding:12px 0;line-height:1.5}
footer{text-align:center;color:var(--muted);font-size:.88rem;margin-top:22px;line-height:1.6}
@media(max-width:560px){.art figure{width:calc(50% - 6px)}.card{padding:16px}}
</style>
</head>
<body>
<div class="wrap">
<header>
<h1>📜 Trivia del Libro de Mormón</h1>
<p class="sub">150 preguntas en español · personajes, lugares, guerras, objetos y datos curiosos, cada una con su referencia.</p>
<div class="art" aria-hidden="true">
<figure><svg viewBox="0 0 120 80" width="100%"><rect x="25" y="14" width="70" height="52" rx="6" fill="#d4a017" stroke="#8a6108" stroke-width="3"/><path d="M35 28h50M35 40h50M35 52h34" stroke="#8a6108" stroke-width="3" stroke-linecap="round"/><circle cx="30" cy="20" r="4" fill="#8a6108"/><circle cx="30" cy="60" r="4" fill="#8a6108"/></svg><figcaption>Las planchas</figcaption></figure>
<figure><svg viewBox="0 0 120 80" width="100%"><path d="M15 58h90l-12 14H30z" fill="#8b5a2b"/><rect x="57" y="14" width="5" height="44" fill="#6b4423"/><path d="M62 16l30 34H62z" fill="#fff7e0" stroke="#c9a227"/><path d="M57 20L34 50h23z" fill="#f3dfae" stroke="#c9a227"/><path d="M5 76q10-6 20 0t20 0 20 0 20 0 20 0" fill="none" stroke="#2e6f8e" stroke-width="3"/></svg><figcaption>El barco de Nefi</figcaption></figure>
<figure><svg viewBox="0 0 120 80" width="100%"><path d="M60 74V44" stroke="#6b4423" stroke-width="6"/><circle cx="60" cy="30" r="22" fill="#2e7d32"/><circle cx="42" cy="40" r="13" fill="#43a047"/><circle cx="78" cy="40" r="13" fill="#43a047"/><circle cx="52" cy="24" r="3.5" fill="#fff"/><circle cx="68" cy="34" r="3.5" fill="#fff"/><circle cx="60" cy="44" r="3.5" fill="#fff"/></svg><figcaption>El árbol de la vida</figcaption></figure>
<figure><svg viewBox="0 0 120 80" width="100%"><rect x="34" y="34" width="52" height="40" fill="#e8dcc0" stroke="#a98c4f" stroke-width="2"/><path d="M28 36L60 14l32 22z" fill="#b8860b"/><rect x="53" y="50" width="14" height="24" fill="#6b4423"/><rect x="40" y="44" width="8" height="10" fill="#fff7e0"/><rect x="72" y="44" width="8" height="10" fill="#fff7e0"/></svg><figcaption>El templo</figcaption></figure>
</div>
</header>

<section id="setup" class="card">
<h2>¿Cómo querés jugar?</h2>
<p>Puntos por dificultad: fácil 100 · media 200 · difícil 300, más bonus de racha (+10 por cada acierto consecutivo previo, hasta +100).</p>
<label for="count">Cantidad de preguntas</label>
<select id="count"><option>10</option><option selected>20</option><option>40</option><option>80</option><option>150</option></select>
<label for="cat">Categoría</label>
<select id="cat"><option value="">Mezcladas (todas)</option></select>
<p id="record" class="ref"></p>
<button class="btn" id="start">Empezar ▶</button>
</section>

<section id="quiz" class="card hidden">
<div class="meta"><span id="progress"></span><span id="score"></span><span id="streak"></span></div>
<div class="bar"><i id="barfill"></i></div>
<div><span class="tag" id="qcat"></span><span class="tag" id="qdiff"></span></div>
<p class="q" id="qtext"></p>
<div id="options"></div>
<div id="feedback" class="feedback hidden"></div>
<button class="btn hidden" id="next">Siguiente →</button>
</section>

<section id="results" class="card hidden">
<h2>Resultado</h2>
<p class="big" id="finalScore"></p>
<p id="finalDetail"></p>
<p id="finalRecord" class="ref"></p>
<div id="reviewWrap" class="review hidden"><h3>Repaso de las que fallaste</h3><div id="review"></div></div>
<button class="btn" id="again">Jugar de nuevo 🔁</button>
<button class="btn alt" id="change">Cambiar opciones</button>
</section>

<footer>Proyecto personal y no oficial, hecho con cariño para estudiar y divertirse.<br>El Libro de Mormón es escritura de La Iglesia de Jesucristo de los Santos de los Últimos Días; este sitio no es un sitio oficial de la Iglesia.</footer>
</div>
<script>
const QUESTIONS = __DATA__;
const POINTS = {"fácil":100,"media":200,"difícil":300};
let deck=[], idx=0, score=0, streak=0, bestStreak=0, correctCount=0, failed=[];
const $ = id => document.getElementById(id);
function shuffle(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function showRecord(){const r=localStorage.getItem("trivia-ldm-record");$("record").textContent=r?("🏆 Tu récord: "+r+" puntos"):"Todavía no tenés récord guardado en este navegador.";}
const cats=[...new Set(QUESTIONS.map(q=>q.categoria))].sort();
cats.forEach(c=>{const o=document.createElement("option");o.value=c;o.textContent=c+" ("+QUESTIONS.filter(q=>q.categoria===c).length+")";$("cat").appendChild(o);});
showRecord();
function start(){
  const n=parseInt($("count").value,10), cat=$("cat").value;
  let pool=cat?QUESTIONS.filter(q=>q.categoria===cat):QUESTIONS.slice();
  deck=shuffle(pool.slice()).slice(0,Math.min(n,pool.length));
  idx=0;score=0;streak=0;bestStreak=0;correctCount=0;failed=[];
  $("setup").classList.add("hidden");$("results").classList.add("hidden");$("quiz").classList.remove("hidden");
  render();
}
function render(){
  const q=deck[idx];
  $("progress").textContent="Pregunta "+(idx+1)+" de "+deck.length;
  $("score").textContent="⭐ "+score+" puntos";
  $("streak").textContent=streak>1?("🔥 Racha de "+streak):"";
  $("barfill").style.width=(idx/deck.length*100)+"%";
  $("qcat").textContent=q.categoria;$("qdiff").textContent=q.dificultad+" · "+POINTS[q.dificultad]+" pts";
  $("qtext").textContent=q.pregunta;
  $("feedback").classList.add("hidden");$("next").classList.add("hidden");
  const box=$("options");box.innerHTML="";
  q.opciones.forEach((op,i)=>{
    const b=document.createElement("button");b.className="opt";b.textContent="ABCD"[i]+". "+op;
    b.onclick=()=>answer(i,b);box.appendChild(b);
  });
}
function answer(i,btn){
  const q=deck[idx], ok=i===q.respuesta;
  [...$("options").children].forEach((b,j)=>{b.disabled=true;if(j===q.respuesta)b.classList.add("ok");else if(j===i)b.classList.add("no");});
  let gained=0;
  if(ok){const bonus=Math.min(streak*10,100);gained=POINTS[q.dificultad]+bonus;score+=gained;streak++;bestStreak=Math.max(bestStreak,streak);correctCount++;}
  else{streak=0;failed.push({q:q,chosen:i});}
  const f=$("feedback");f.className="feedback "+(ok?"ok":"no");
  f.innerHTML=(ok?("✅ ¡Correcto! +"+gained+" puntos. "):("❌ No era esa. La correcta era: <strong>"+q.opciones[q.respuesta]+"</strong>. "))
    +q.dato+' <span class="ref">('+q.referencia+')</span>';
  $("score").textContent="⭐ "+score+" puntos";
  $("streak").textContent=streak>1?("🔥 Racha de "+streak):"";
  $("next").textContent=idx+1<deck.length?"Siguiente →":"Ver resultado 🏁";
  $("next").classList.remove("hidden");
}
$("next").onclick=()=>{idx++;if(idx<deck.length)render();else finish();};
function finish(){
  $("quiz").classList.add("hidden");$("results").classList.remove("hidden");
  $("finalScore").textContent=score+" puntos";
  $("finalDetail").textContent="Acertaste "+correctCount+" de "+deck.length+" ("+Math.round(correctCount/deck.length*100)+"%). Mejor racha: "+bestStreak+".";
  const prev=parseInt(localStorage.getItem("trivia-ldm-record")||"0",10);
  if(score>prev){localStorage.setItem("trivia-ldm-record",String(score));$("finalRecord").textContent="🏆 ¡Nuevo récord guardado en este navegador!";}
  else $("finalRecord").textContent="🏆 Tu récord sigue siendo "+prev+" puntos.";
  const rw=$("reviewWrap"),rv=$("review");rv.innerHTML="";
  if(failed.length){rw.classList.remove("hidden");
    failed.forEach(({q,chosen})=>{const d=document.createElement("div");
      d.innerHTML="<strong>"+q.pregunta+"</strong><br>Tu respuesta: "+q.opciones[chosen]+"<br>Correcta: <strong>"+q.opciones[q.respuesta]+"</strong><br>"+q.dato+' <span class="ref">('+q.referencia+')</span>';
      rv.appendChild(d);});
  } else rw.classList.add("hidden");
  showRecord();
}
$("start").onclick=start;
$("again").onclick=start;
$("change").onclick=()=>{$("results").classList.add("hidden");$("setup").classList.remove("hidden");showRecord();};
</script>
</body>
</html>
"""

def main():
    questions = build_questions()
    (ROOT / "questions.json").write_text(
        json.dumps(questions, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    html = HTML.replace("__DATA__", json.dumps(questions, ensure_ascii=False))
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print(f"OK: {len(questions)} preguntas -> index.html + questions.json")

if __name__ == "__main__":
    main()
