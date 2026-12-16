"""
PROYECTO DE AJEDREZ - ENTREGA 3 - FUNDAMENTOS DE PROGRAMACIÓN

DESCRIPCIÓN:
Programa de ajedrez que permite jugar una partida entre dos
jugadores, validar movimientos, detectar situaciones de jaque
y jaque mate, y guardar y recuperar partidas.

También permite consultar estadísticas de los movimientos
y visualizar gráficamente el desarrollo de la partida.

EJECUCIÓN:
Para ejecutar el programa, utilizar:

py "ENTREGA 3.py"

REQUISITOS:
Es necesario tener instalada la biblioteca matplotlib.

Para instalarla:
py -m pip install matplotlib

ÓRDENES DISPONIBLES:
- Introducir un movimiento indicando origen y destino (ej. e2 e4).
- exportar: exporta el historial de movimientos a CSV.
- estadisticas: muestra el resumen y el gráfico de movimientos.
- salir: finaliza la partida.

ARCHIVOS:
- partida.txt: almacena el historial de la partida.
- partida.csv: contiene el historial exportado.

VISUALIZACIÓN:
Al iniciar la partida se puede elegir si se desea visualizar
el tablero gráficamente durante el juego.
"""


class Pieza :
    # Clase base de la que heredan todas las piezas del ajedrez.
    """
    Representa una pieza de ajedrez.
    Almacena el color, el símbolo y el nombre de la pieza,
    y tambien las funciones para describirla y comprobar su color.
    """
    def __init__(self, color: str, simbolo: str, nombre: str) -> None:
        """
    Inicializa una pieza de ajedrez con su color, símbolo y nombre.
    """
        self.color: str = color
        self.simbolo: str = simbolo
        self.nombre: str = nombre

    def describir(self) -> str:
        """
    Devuelve una descripción de la pieza formada por su nombre y color.

    Returns:
    Cadena de texto con el nombre y el color de la pieza.
    """
        return self.nombre + " " + self.color
    
    def es_del_color(self, color: str) -> bool:
        """
    Comprueba si la pieza pertenece al color indicado.
    Returns:
    True si la pieza pertenece al color indicado y False en caso contrario.
    """
        return self.color == color

class Peon(Pieza) :
    """
    Representa un peón de ajedrez. Es una clase que
    hereda los atributos y funciones de la clase Pieza.

    Comprueba si un movimiento del peón es válido teniendo
    en cuenta su dirección, los avances de una o dos casillas al iniciar,
    y las capturas en diagonal.
    """
    def __init__(self, color: str) -> None:
        """
    Inicializa un peón de ajedrez asignándole su color y símbolo.
    """
        if color == "blanca":
            simbolo : str = "♙"
        else :
            simbolo : str = "♟"
        super().__init__(color , simbolo , "peon")


    # El peón avanza o retrocede una fila según su color y solo puede capturar
    # en diagonal, cuando la pieza contraria está una fila y una columna de distancia.
    def es_movimiento_valido(self , fila : int , fila_destino : int , columna : int , columna_destino :int , tablero : list[list]) -> bool :
        """
    Comprueba si un movimiento del peón es válido según sus reglas.

    Tiene en cuenta los avances de una o dos casillas, dependiendo
    de su posición inicial, y las capturas en diagonal.

    Parámetros:
    fila: Fila de origen del peón.
    columna: Columna de origen del peón.
    tablero: Estado actual del tablero de ajedrez.
    Returns:
    True si el movimiento cumple las reglas del peón
    y False en caso contrario.
    """
        es_movimiento_valido : bool = False

        if self.color == "blanca" and fila_destino == fila - 1 and columna == columna_destino :
            if tablero[fila_destino][columna_destino] == "":
                es_movimiento_valido = True

        if self.color == "negras" and fila_destino == fila + 1 and columna == columna_destino :
            if tablero[fila_destino][columna_destino] == "" :
                es_movimiento_valido = True


        if self.color == "blanca" and fila == 7 and fila_destino == fila - 2 and columna == columna_destino:
            if tablero[6][columna] != "" or tablero[5][columna] != "":
                es_movimiento_valido = False
            else:
                es_movimiento_valido = True

        if self.color == "negras" and fila == 2 and fila_destino == fila + 2 and columna == columna_destino:
            if tablero[3][columna] != "" or tablero[4][columna] != "":
                es_movimiento_valido = False
            else:
                es_movimiento_valido = True

        if self.color == "blanca" and fila_destino == fila - 1 and (columna_destino == columna + 1 or columna_destino == columna - 1):
            if tablero[fila_destino][columna_destino] != "" and tablero[fila_destino][columna_destino].color != self.color :
                es_movimiento_valido = True

        if self.color == "negras" and fila_destino == fila + 1 and (columna_destino == columna + 1 or columna_destino == columna - 1):
            if tablero[fila_destino][columna_destino] != "" and tablero[fila_destino][columna_destino].color != self.color:
                es_movimiento_valido = True

        return es_movimiento_valido

class Torre(Pieza) :
    """
    Representa una torre de ajedrez. Es una clase que
    hereda los atributos y funciones de la clase Pieza.

    Comprueba si un movimiento es válido teniendo en cuenta
    que la torre se desplaza horizontal o verticalmente
    y que no puede atravesar otras piezas.
    """
    def __init__(self, color: str) -> None:
        """
    Inicializa una torre de ajedrez asignándole su color y símbolo.
    """
        if color == "blanca":
            simbolo : str = "♖"
        else :
            simbolo : str = "♜"
        super().__init__(color , simbolo , "torre")

    # La torre se mueve cuando la fila o la columna de origen coincide con la de destino,
    # siempre que no haya piezas que bloqueen el recorrido.
    def es_movimiento_valido(self, fila : int , fila_destino: int ,columna: int , columna_destino: int, tablero: list[list])-> bool :
        """
    Comprueba si un movimiento de la torre es válido según sus reglas.

    Verifica que el movimiento sea horizontal o vertical y que
    no existan piezas entre la posición de origen y la de destino.

    Parámetros:
    fila: Fila de origen de la torre.
    columna: Columna de origen de la torre.
    tablero: Estado actual del tablero de ajedrez.
    Returns:
    True si el movimiento cumple las reglas de la torre
    y False en caso contrario.
    """
        es_movimiento_valido : bool = False

        if (fila == fila_destino or columna == columna_destino) and (fila != fila_destino or columna != columna_destino):
            es_movimiento_valido = True
            if columna == columna_destino :

                if fila_destino > fila:
                    for i in range(fila + 1, fila_destino):
                        if tablero[i][columna] != "":
                            es_movimiento_valido = False
                elif fila_destino < fila :

                    for j in range(fila_destino + 1, fila):
                        if tablero[j][columna] != "":
                            es_movimiento_valido = False
            elif fila == fila_destino :
                if columna_destino > columna:
                    for i in range(columna + 1, columna_destino):
                        if tablero[fila][i] != "":
                            es_movimiento_valido = False
                elif columna_destino < columna :
                    for j in range(columna_destino + 1 , columna) :
                        if tablero[fila][j] != "" :
                            es_movimiento_valido = False
                            
        return es_movimiento_valido

class Caballo(Pieza) :
    """
    Representa un caballo de ajedrez. Es una clase que
    hereda los atributos y funciones de la clase Pieza.

    Comprueba si un movimiento es válido teniendo en cuenta
    que el caballo se desplaza en forma de "L"
    y que puede atravesar otras piezas.
    """
    def __init__(self, color: str) -> None:
        """
    Inicializa un caballo de ajedrez asignándole su color y símbolo.
    """
        if color == "blanca":
            simbolo : str = "♘"
        else :
            simbolo : str = "♞"
        super().__init__(color , simbolo , "caballo")

    # El caballo se mueve cuando la diferencia entre filas y columnas es de 2 y 1,
    #respectivamente, o de 1 y 2, pudiendo saltar sobre otras piezas.
    def es_movimiento_valido(self , fila : int , fila_destino: int , columna: int , columna_destino: int , tablero: list[list]) -> bool :
        """
    Comprueba si un movimiento del caballo es válido según sus reglas.

    Verifica que el desplazamiento tenga forma de "L", avanzando
    dos casillas en una dirección y una en perpendicular.
    El caballo puede saltar sobre otras piezas.

    Parámetros:
    fila: Fila de origen del caballo.
    columna: Columna de origen del caballo.
    tablero: Estado actual del tablero de ajedrez.
    Returns:
    True si el movimiento cumple las reglas del caballo
    y False en caso contrario.
    """
        es_movimiento_valido : bool = False
        if (abs(fila_destino - fila) == 2 and abs(columna_destino - columna) == 1) or (abs(fila_destino - fila) == 1 and abs(columna_destino - columna) == 2):
            es_movimiento_valido = True

        return es_movimiento_valido

class Alfil(Pieza) :
    """
    Representa un alfil de ajedrez.Es una clase que 
    hereda los atributos y funciones de la clase Pieza.

    Comprueba si un movimiento es válido teniendo en cuenta
    que el alfil se desplaza en diagonal
    y que no puede atravesar otras piezas.
    """
    def __init__(self, color: str) -> None:
        """
    Inicializa un alfil de ajedrez asignándole su color y símbolo.
    """
        if color == "blanca":
            simbolo : str = "♗"
        else :
            simbolo : str = "♝"
        super().__init__(color , simbolo , "alfil")

    # El alfil se mueve cuando la diferencia absoluta entre filas y columnas es la misma,
    # siempre que no haya piezas que bloqueen el recorrido.
    def es_movimiento_valido(self , fila : int , fila_destino: int , columna: int , columna_destino: int , tablero: list[list]) -> bool:
        """
    Comprueba si un movimiento del alfil es válido según sus reglas.

    Verifica que el desplazamiento sea diagonal y que no existan
    piezas entre la posición de origen y la de destino.

    Parámetros:
    fila: Fila de origen del alfil.
    columna: Columna de origen del alfil.
    tablero: Estado actual del tablero de ajedrez.
    Returns:
    True si el movimiento cumple las reglas del alfil
    y False en caso contrario.
    """
        es_movimiento_valido: bool = False
        if abs(fila_destino - fila) == abs(columna_destino - columna) and (fila != fila_destino or columna != columna_destino):
            es_movimiento_valido = True

            if fila > fila_destino and columna < columna_destino :
                j : int = columna + 1
                for i in range ( fila - 1 , fila_destino , -1) :
                    if tablero[i][j] != "" :
                        es_movimiento_valido = False
                    j += 1
            if fila > fila_destino and columna > columna_destino :
                j : int = columna - 1
                for i in range ( fila -1 , fila_destino , -1) :
                    if tablero[i][j] != "":
                        es_movimiento_valido = False
                    j -= 1
            if fila < fila_destino and columna < columna_destino :
                j: int = columna + 1
                for i in range (fila + 1 , fila_destino):
                    if tablero[i][j] != "":
                        es_movimiento_valido = False
                    j += 1
            if fila < fila_destino and columna > columna_destino :
                j : int = columna - 1
                for i in range ( fila + 1 , fila_destino) :
                    if tablero[i][j] != "" :
                        es_movimiento_valido = False
                    j -= 1
        return es_movimiento_valido

class Rey(Pieza) :
    """
    Representa un rey de ajedrez.Es una clase que
    hereda los atributos y funciones de la clase Pieza.

    Comprueba si un movimiento es válido teniendo en cuenta
    que el rey puede desplazarse una casilla en cualquier dirección :
    horizontal , vertical o diagonal.
    """
    def __init__(self, color: str) -> None:
        """
    Inicializa un rey de ajedrez asignándole su color y símbolo.
    """
        if color == "blanca":
            simbolo : str = "♔"
        else :
            simbolo : str = "♚"
        super().__init__(color , simbolo , "rey")

    # El rey puede moverse cuando la diferencia entre filas y columnas no supera una casilla
    # y no se encuentra en su posición actual.
    def es_movimiento_valido(self , fila : int , fila_destino : int , columna : int , columna_destino : int , tablero : list[list]) -> bool :
        """
    Comprueba si un movimiento del rey es válido según sus reglas.

    Verifica que el desplazamiento sea de una casilla como máximo
    en horizontal, vertical o diagonal, y que no permanezca
    en la misma posición.

    Parámetros:
    fila: Fila de origen del rey.
    columna: Columna de origen del rey.
    tablero: Estado actual del tablero de ajedrez.
    Returns:
    True si el movimiento cumple las reglas del rey
    y False en caso contrario.
    """
        es_movimiento_valido : bool = False
        if abs(fila_destino - fila) <= 1 and abs(columna_destino - columna) <= 1 and (fila != fila_destino or columna != columna_destino):
            es_movimiento_valido = True

        return es_movimiento_valido

class Dama(Pieza) :
    """
    Representa una dama de ajedrez.Es una clase que 
    hereda los atributos y métodos de la clase Pieza.

    Comprueba si un movimiento es válido teniendo en cuenta
    que la dama puede desplazarse horizontal , vertical o diagonalmente
    y que no puede atravesar otras piezas.
    """
    def __init__(self, color: str) -> None:
        """
    Inicializa una dama de ajedrez asignándole su color y símbolo.
    """
        if color == "blanca":
            simbolo : str = "♕"
        else :
            simbolo : str = "♛"
        super().__init__(color , simbolo , "dama")

    # La dama combina los movimientos de la torre y el alfil: se mueve en línea recta
    # horizontal, vertical o diagonal, siempre que no haya piezas que bloqueen el recorrido.
    def es_movimiento_valido(self, fila : int, fila_destino : int, columna : int, columna_destino : int, tablero : list[list]) -> bool:
        """
    Comprueba si un movimiento de la dama es válido según sus reglas.

    Utiliza los métodos de las clases Torre y Alfil para comprobar
    si el desplazamiento es horizontal, vertical o diagonal,
    y si no existen piezas que bloqueen el recorrido.

    Parámetros:
    fila: Fila de origen de la dama.
    columna: Columna de origen de la dama.
    tablero: Estado actual del tablero de ajedrez.
    Returns:
    True si el movimiento cumple las reglas de la dama
    y False en caso contrario.
    """
        torre : Torre = Torre(self.color)
        alfil : Alfil = Alfil(self.color)
        
        if torre.es_movimiento_valido(fila, fila_destino, columna, columna_destino, tablero) or alfil.es_movimiento_valido(fila, fila_destino, columna, columna_destino, tablero):
            return True 
        else:
            return False

class Tablero :
    """
    Representa el tablero de ajedrez.

    Se encarga de construir e imprimir el tablero, gestionar
    los movimientos de las piezas y realizar comprobaciones
    relacionadas con el jaque y la disponibilidad de movimientos
    válidos para evitar que el rey quede amenazado.
    """
    def __init__(self) -> None :
        """
    Inicializa el tablero de ajedrez como una lista vacía.
    """
        self.tablero : list[list[Pieza|str]] = []

    def tablero_construccion(self) -> None:
        """
    Construye la estructura inicial del tablero de ajedrez.

    Crea una matriz de 9 filas y 9 columnas, dejando las casillas
    vacías y estableciendo las letras que identifican las columnas
    en la primera fila.
    """
        # Se construye el tablero mediante una matriz de 9x9, reservando
        # la primera fila y la primera columna para las coordenadas del tablero.
        for i in range (9) :
            fila_vacia : list[str] = []
            for j in range (9):
                fila_vacia.append("")
            self.tablero.append(fila_vacia)
            
        self.tablero[0] = [".", "a ", "b ", "c ", "d ", "e ", "f ", "g ", "h "]

    def tablero_imprimir(self) -> None :
        """
    Imprime por pantalla el estado actual del tablero.

    Representa las piezas mediante sus símbolos y muestra
    las casillas vacías y las referencias de las columnas.
    """
        # Se recorre la matriz y se imprimen las coordenadas, las casillas vacías
        # y los símbolos de las piezas para representar el tablero en la consola.Se utilizan espacios para separar visualmente
        # el contenido de las casillas y dos saltos de línea para separar las filas.
        for i in range (9):
            for j in range (9):
                if i == 0 or j == 0 or self.tablero[i][j] == "":
                    contenido : str = str(self.tablero[i][j])
                else:
                    contenido : str = self.tablero[i][j].simbolo
                # Se centra el contenido de cada casilla en un espacio fijo de 4 caracteres
                # para mantener las piezas y las coordenadas alineadas en el tablero.
                print(f"{contenido:^4}", end="")
            print()
            print()

    def mover_pieza(self, fila : int, fila_destino : int, columna : int, columna_destino : int) -> None:
        """
    Traslada una pieza desde su posición de origen hasta la de destino.

    Parámetros:
    fila: Fila de origen de la pieza.
    columna: Columna de origen de la pieza.
    """
        pieza : Pieza = self.tablero[fila][columna]
        self.tablero[fila_destino][columna_destino] = pieza
        self.tablero[fila][columna] = ""

    def buscar_rey( self , color : str) -> tuple[ int, int] | None :
        """
    Busca la posición del rey del color indicado en el tablero.
    Returns:
    Tupla con la fila y la columna del rey si se encuentra,
    o None si no aparece en el tablero.
    """
        for i in range ( 1 , 9) :
            for j in range (1 , 9) :
                pieza : Pieza | str = self.tablero[i][j]

                if pieza != "" :
                    if pieza.nombre == "rey" and pieza.color == color :
                        return i,j

        return None

    def esta_en_jaque( self , color : str) -> bool :
        """
    Comprueba si el rey del color indicado se encuentra en jaque.

    Localiza al rey y comprueba si alguna pieza del color contrario
    puede realizar un movimiento válido hasta su posición.
    Returns:
    True si el rey está en jaque y False en caso contrario.
    """
        posicion_rey :tuple[ int, int] | None = self.buscar_rey(color)
        if posicion_rey is None:
            return False

        fila_rey : int = posicion_rey[0]
        columna_rey : int = posicion_rey[1]
        # Se identifica el color contrario al del rey para comprobar si alguna de sus piezas lo amenaza.
        if color == "blanca":
            color_contrario : str = "negras"
        else:
            color_contrario : str = "blanca"

        for i in range(1, 9):
            for j in range(1, 9):
                pieza : Pieza | str = self.tablero[i][j]
                
                if pieza != "":
                    if pieza.color == color_contrario:
                        
                        if pieza.es_movimiento_valido(i, fila_rey, j, columna_rey, self.tablero) :
                            return True

        return False

    def tiene_movimientos_validos(self, color : str)-> bool:
        """
    Comprueba si el jugador del color indicado dispone de movimientos válidos.

    Recorre las piezas del jugador y prueba sus posibles movimientos.
    Para cada movimiento válido, comprueba si el rey queda fuera de jaque,
    restaurando después el estado original del tablero.

    Returns:
    True si existe al menos un movimiento que no deja al rey en jaque
    y False si no existe ninguno.
    """
        for i in range(1, 9):
            for j in range(1, 9):
                pieza : Pieza= self.tablero[i][j]
                
                if pieza != "":
                    if pieza.color == color:
                        # Se prueban los posibles destinos de cada pieza para comprobar si existe algún movimiento legal.
                        for fila_destino in range(1, 9):
                            for columna_destino in range(1, 9):
                                pieza_destino : Pieza | str = self.tablero[fila_destino][columna_destino]
                                
                                if pieza_destino == "" or pieza_destino.color != color:
                                    
                                    if pieza_destino != "" and pieza_destino.nombre == "rey":
                                        continue
                                    
                                    if pieza.es_movimiento_valido(i, fila_destino, j, columna_destino, self.tablero):
                                        
                                        pieza_capturada : Pieza | str = self.tablero[fila_destino][columna_destino]
                                        
                                        self.mover_pieza(i, fila_destino, j, columna_destino)
                                        
                                        if not self.esta_en_jaque(color):
                                            
                                            self.mover_pieza(fila_destino, i, columna_destino, j)
                                            self.tablero[fila_destino][columna_destino] = pieza_capturada
                                            
                                            return True
                                        # Se deshace el movimiento de prueba para recuperar la posición original del tablero.
                                        self.mover_pieza(fila_destino, i, columna_destino, j)
                                        self.tablero[fila_destino][columna_destino] = pieza_capturada
                                    
        return False


# Variables globales que permiten conservar la misma ventana gráfica
# y actualizar su contenido después de cada movimiento.
figura_grafica = None
ejes_graficos = None

def mostrar_tablero_grafico(tablero_actual: Tablero) -> None:
    """
    Muestra y actualiza gráficamente el estado actual del tablero.
    """
    global figura_grafica, ejes_graficos
    # Se crea la ventana gráfica únicamente la primera vez que se muestra el tablero.
    if figura_grafica is None:
        plt.ion()
        figura_grafica, ejes_graficos = plt.subplots(figsize=(8, 8))
        figura_grafica.patch.set_facecolor("honeydew")

    # Se limpia el contenido anterior para representar la nueva posición.
    ejes_graficos.clear()
    ejes_graficos.set_facecolor("mintcream")

    # Se dibujan las 64 casillas alternando dos colores.
    for fila in range(8):
        for columna in range(8):

            if (fila + columna) % 2 == 0:
                color_casilla = "mintcream"
            else:
                color_casilla = "darkseagreen"

            ejes_graficos.add_patch(plt.Rectangle((columna, 7 - fila),1,1,facecolor=color_casilla))

            # Se obtiene la pieza correspondiente a cada posición del tablero.
            pieza = tablero_actual.tablero[fila + 1][columna + 1]

            # Si la casilla está ocupada, se dibuja el símbolo de la pieza.
            if pieza != "":
                if pieza.color == "blancas":
                    color_pieza = "white"
                else:
                    color_pieza = "black"

                ejes_graficos.text(columna + 0.5,7 - fila + 0.5,pieza.simbolo,fontsize=32,ha="center",va="center",color=color_pieza)

    # Se muestran las coordenadas de las columnas y las filas.
    ejes_graficos.set_xticks(range(8))
    ejes_graficos.set_xticklabels(["a", "b", "c", "d", "e", "f", "g", "h"])

    ejes_graficos.set_yticks(range(8))
    ejes_graficos.set_yticklabels(["1", "2", "3", "4", "5", "6", "7", "8"])

    # Se ajustan los límites y las proporciones para mantener el tablero cuadrado.
    ejes_graficos.set_xlim(0, 8)
    ejes_graficos.set_ylim(0, 8)
    ejes_graficos.set_aspect("equal")
    ejes_graficos.set_title("Tablero de ajedrez", fontsize=16)

    # Se actualiza la ventana gráfica sin crear una nueva.
    figura_grafica.canvas.draw_idle()
    plt.pause(0.1)

tablero: Tablero = Tablero()

def inicializar_tablero() -> None :
    """
    Inicializa el tablero de ajedrez con la disposición inicial
    de todas las piezas blancas y negras.

    Crea un objeto de la clase Tablero, construye su estructura
    y coloca cada pieza en su posición correspondiente.
    """
    global tablero
    tablero = Tablero()

    tablero.tablero_construccion()
    # Se colocan las piezas de ambos jugadores en sus posiciones iniciales.
    tablero.tablero[8][5] = Rey("blanca")
    tablero.tablero[8][4] = Dama("blanca")
    tablero.tablero[8][3]= Alfil("blanca")
    tablero.tablero[8][2]= Caballo("blanca")
    tablero.tablero[8][1]= Torre("blanca")
    tablero.tablero[8][6]= Alfil("blanca")
    tablero.tablero[8][7]= Caballo("blanca")                   
    tablero.tablero[8][8]= Torre("blanca")
    
    for columna in range (1,9):
        tablero.tablero[7][columna]=Peon("blanca")
        
    tablero.tablero[1][5] = Rey("negras")
    tablero.tablero [1][4]= Dama("negras")               
    tablero.tablero[1][3]= Alfil("negras")
    tablero.tablero[1][2]= Caballo("negras")
    tablero.tablero[1][1]= Torre("negras")
    tablero.tablero[1][6]= Alfil("negras")
    tablero.tablero[1][7]= Caballo("negras")                  
    tablero.tablero[1][8]= Torre("negras")
    
    for columna in range (1,9):
        tablero.tablero[2][columna]=Peon("negras")
        
        
    for fila in range (1,9):
        tablero.tablero[fila][0]= 9 - fila


# Relacionan las coordenadas del ajedrez con los índices utilizados en la matriz.
columnas_dict : dict[str , int] = {".":0, "a ": 1, "b ": 2, "c ": 3, "d ": 4, "e ": 5, "f ": 6, "g ": 7, "h ": 8,}
filas_dict : dict[int , int] = {8: 1, 7: 2, 6: 3, 5: 4, 4: 5, 3: 6, 2: 7, 1: 8}

estado: str = "turno_blancas"

import os
import csv
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

historial: list[str] = []

def mostrar_historial() -> None:
    """
    Muestra todas las jugadas realizadas durante la partida.
    """
    print("HISTORIAL DE JUGADAS")
    # Se recorren los movimientos de dos en dos, uno por cada jugador
    for i in range(0, len(historial), 2):
        # Se calcula el número de la jugada.
        numero_jugada: int = (i // 2) + 1
        # Se obtiene y separa el movimiento de las blancas
        movimiento_blancas: str = historial[i]
        origen_blancas: str = movimiento_blancas.split()[0]
        destino_blancas: str = movimiento_blancas.split()[1]
        print(numero_jugada, ". Blancas:", origen_blancas, "→", destino_blancas)

        # Se comprueba si existe un movimiento de las negras en esa jugada.
        if i + 1 < len(historial):
            movimiento_negras: str = historial[i + 1]
            origen_negras: str = movimiento_negras.split()[0]
            destino_negras: str = movimiento_negras.split()[1]

            print( "--" " Negras:", origen_negras, "→", destino_negras)

def actualizar_tablero() -> None:
    """
    Limpia la consola y muestra el estado actual del tablero
    de ajedrez.
    """
    # Se utiliza os.system("cls") para limpiar la consola en Windows
    # y mostrar el tablero actualizado sin acumular posiciones anteriores.
    os.system("cls")
    # Se muestra el tablero actualizado y el historial de jugadas.
    tablero.tablero_imprimir()
    mostrar_historial()

def guardar_historial( movimientos : list[str] , ruta : str) -> None :
    """
    Guarda el historial de movimientos de una partida en un archivo
    de texto, escribiendo cada movimiento en una línea diferente.

    Parámetros:
    movimientos: Lista con los movimientos realizados durante la partida.
    ruta: Ruta del archivo donde se guardará el historial.
    """
    try :
        # Se abre el archivo en modo escritura para guardar el historial actualizado.
        with open (ruta , "w") as archivo :
            # Cada movimiento se almacena en una línea independiente.
            for movimiento in movimientos :
                archivo.write(movimiento + "\n")
    except OSError as error :
        raise OSError("No se pudo guardar la partida: " + str(error))
    except OSError as error:
        print(error)

def cargar_historial(ruta: str) -> list[str]:
    """
    Carga el historial de movimientos de una partida desde un archivo
    de texto, almacenando cada movimiento en una lista.

    Parámetros:
    ruta: Ruta del archivo desde el que se leerá el historial.
    Returns:
    Una lista con los movimientos guardados en el archivo.
    """
    # Se crea una lista vacía para almacenar los movimientos recuperados.
    movimientos : list[str] = []

    try :
        # Se abre el archivo en modo lectura para recuperar los movimientos.
        with open(ruta, "r") as archivo:
            # Se eliminan los saltos de línea para recuperar cada movimiento como una cadena independiente.
            for linea in archivo:
                movimientos.append(linea.strip())

    except FileNotFoundError:
        raise

    return movimientos

def exportar_historial_csv(movimientos: list[str], ruta: str) -> None:
    """
    Exporta el historial de movimientos de una partida a un archivo CSV.
    Cada movimiento se almacena en una fila con su número,
    el turno correspondiente y las casillas de origen y destino.

    Parámetros:
    movimientos: Lista con los movimientos realizados durante la partida.
    ruta: Ruta del archivo CSV donde se exportará el historial.
    """
    try :
        # Se abre el archivo CSV en modo escritura
        # Se utiliza newline="" para evitar líneas en blanco que sobran en el archivo CSV.
        with open(ruta, "w", newline="") as archivo:

            # Se utiliza el punto y coma como separador de las columnas del archivo.
            escritor = csv.writer(archivo , delimiter = ";")
            # Se escriben los nombres de las columnas del archivo CSV
            escritor.writerow(["numero", "turno", "origen", "destino"])
            numero : int = 1
            # Se recorren todos los movimientos guardados en la lista.
            for movimiento in movimientos:
                origen : str
                destino : str
                origen, destino = movimiento.split()
                # El número de movimiento permite identificar a qué jugador corresponde cada jugada.
                if numero % 2 == 1:
                    turno : str = "blancas"
                else:
                    turno : str = "negras"
                escritor.writerow([numero, turno, origen, destino])
                # Se incrementa el número para el siguiente movimiento.
                numero += 1
    except OSError as error:
        raise OSError("No se pudo exportar el historial: " + str(error))


def inicializar_tablero_auxiliar(tablero_auxiliar: Tablero) -> None:
    """
    Inicializa un tablero auxiliar con la disposición inicial
    de todas las piezas blancas y negras.
    """

    tablero_auxiliar.tablero_construccion()

    # Se colocan las piezas blancas.
    tablero_auxiliar.tablero[8][5] = Rey("blanca")
    tablero_auxiliar.tablero[8][4] = Dama("blanca")
    tablero_auxiliar.tablero[8][3] = Alfil("blanca")
    tablero_auxiliar.tablero[8][2] = Caballo("blanca")
    tablero_auxiliar.tablero[8][1] = Torre("blanca")
    tablero_auxiliar.tablero[8][6] = Alfil("blanca")
    tablero_auxiliar.tablero[8][7] = Caballo("blanca")
    tablero_auxiliar.tablero[8][8] = Torre("blanca")

    for columna in range(1, 9):
        tablero_auxiliar.tablero[7][columna] = Peon("blanca")

    # Se colocan las piezas negras.
    tablero_auxiliar.tablero[1][5] = Rey("negras")
    tablero_auxiliar.tablero[1][4] = Dama("negras")
    tablero_auxiliar.tablero[1][3] = Alfil("negras")
    tablero_auxiliar.tablero[1][2] = Caballo("negras")
    tablero_auxiliar.tablero[1][1] = Torre("negras")
    tablero_auxiliar.tablero[1][6] = Alfil("negras")
    tablero_auxiliar.tablero[1][7] = Caballo("negras")
    tablero_auxiliar.tablero[1][8] = Torre("negras")

    for columna in range(1, 9):
        tablero_auxiliar.tablero[2][columna] = Peon("negras")

    for fila in range(1, 9):
        tablero_auxiliar.tablero[fila][0] = 9 - fila


def recopilar_los_movimientos(movimientos: list[str]) -> None:
    """
    Calcula las estadísticas de los movimientos de una partida.
    """
    global estado

    tablero_auxiliar: Tablero = Tablero()
    inicializar_tablero_auxiliar(tablero_auxiliar)

    estado_original: str = estado
    estado = "turno_blancas"

    estadisticas = {"blancas": {"peon": 0,"torre": 0,"caballo": 0,"alfil": 0,"dama": 0,"rey": 0},"negras": {"peon": 0,"torre": 0,"caballo": 0,"alfil": 0,"dama": 0,"rey": 0}}
    
    try:
        for movimiento in movimientos:
            casillas: list[str] = movimiento.split()
            casilla_origen: str = casillas[0]
            casilla_destino: str = casillas[1]

            numero_origen: int = int(casilla_origen[1])
            letra_origen: str = casilla_origen[0] + " "
            
            fila: int = filas_dict[numero_origen]
            columna: int = columnas_dict[letra_origen]

            numero_destino: int = int(casilla_destino[1])
            letra_destino: str = casilla_destino[0] + " "

            pieza: Pieza | str = tablero_auxiliar.tablero[fila][columna]

            if pieza != "":
                color: str = "blancas" if pieza.color == "blanca" else "negras"
                nombre: str = pieza.nombre
                
                estadisticas[color][nombre] += 1

            movimiento_valido : bool = pasar_fila_columna(casilla_origen,casilla_destino,numero_origen,numero_destino,letra_origen,letra_destino,guardar=False,mostrar=False,tablero_auxiliar=tablero_auxiliar)

            if movimiento_valido:
                if estado == "turno_blancas":
                    estado = "turno_negras"
                else:
                    estado = "turno_blancas"
    finally :
        estado = estado_original

    # Se muestran los recuentos por consola
    print("\nRECUENTOS DE LA PARTIDA")

    for color, piezas_color in estadisticas.items():
        print(f"\nMovimientos de las {color}:")

        for pieza, cantidad in piezas_color.items():
            print(f"{pieza.capitalize()}: {cantidad}")

    # Se preparan los datos para el gráfico
    piezas: list[str] = list(estadisticas["blancas"].keys())

    movimientos_blancas: list[int] = [estadisticas["blancas"][pieza] for pieza in piezas]

    movimientos_negras: list[int] = [estadisticas["negras"][pieza] for pieza in piezas]

    # Se crea el gráfico
    # Se crea la figura y los ejes donde se representará el gráfico.
    figura, ejes = plt.subplots(figsize=(10, 6))
    # Se establecen los colores de fondo de la figura y del gráfico.
    figura.patch.set_facecolor("honeydew")
    ejes.set_facecolor("mintcream")
    # Se calculan las posiciones de las piezas y se establece la anchura de las barras.
    posiciones: list[int] = list(range(len(piezas)))
    ancho: float = 0.35
    # Se representan los movimientos de las blancas y las negras mediante barras agrupadas.
    barras_blancas = ejes.bar([posicion - ancho / 2 for posicion in posiciones],movimientos_blancas,width=ancho,color="lightblue",label="Blancas")

    barras_negras = ejes.bar([posicion + ancho / 2 for posicion in posiciones],movimientos_negras,width=ancho,color="lightyellow",label="Negras")

    # Se sustituyen las barras originales por otras con los extremos redondeados.
    for barra in list(barras_blancas) + list(barras_negras):
        x: float = barra.get_x()
        y: float = barra.get_y()
        ancho_barra: float = barra.get_width()
        altura: float = barra.get_height()

        barra.set_visible(False)

        if altura > 0:
            ejes.add_patch(plt.matplotlib.patches.FancyBboxPatch((x, y),ancho_barra,altura,boxstyle="round,pad=0,rounding_size=0.08",facecolor=barra.get_facecolor(),edgecolor="none"))

        # Se muestra el número de movimientos encima de cada barra.
        if altura > 0:
            ejes.text(x + ancho_barra / 2,altura,str(int(altura)),ha="center",va="bottom",fontsize=9)
    # Se colocan los nombres de las piezas debajo de cada grupo de barras.
    ejes.set_xticks(posiciones, [pieza.capitalize() for pieza in piezas])
    ejes.tick_params(axis="x", length=0)
    # Se añaden el nombre del eje vertical y el título del gráfico.
    ejes.set_ylabel("Número de movimientos")
    ejes.set_title("Movimientos por tipo de pieza", fontsize=15, fontweight="bold")
    # Se añade una cuadrícula horizontal para facilitar la lectura de los valores.
    ejes.grid(axis="y", linestyle="--", alpha=0.25)
    ejes.set_axisbelow(True)
    # Se incorpora una leyenda para distinguir los movimientos de ambos colores.
    ejes.legend(handles=[Patch(facecolor="lightblue", label="Blancas"),Patch(facecolor="lightyellow", label="Negras")],frameon=False)
    # Se ajusta la distribución de los elementos y se muestra el gráfico.
    figura.tight_layout()
    plt.show()

def cambio_turno_negras() -> str :
    """
    Cambia el turno de blancas a negras
    """
    return "turno_negras"

def cambio_turno_blancas() -> str:
    """
    Cambia el turno de negras a blancas
    """
    return "turno_blancas"

def es_casilla_valida(casilla : str) -> bool:
    """
    Comprueba si una casilla introducida corresponde a una posición
    válida del tablero de ajedrez.
    Returns:
    True si la casilla es válida y False en caso contrario.
    """
    return len(casilla) == 2 and casilla[0] + " " in columnas_dict and casilla[1].isdigit() and  int(casilla[1]) in filas_dict

def procesar_casilla(casilla : str) -> bool:
    """
    Comprueba si la casilla introducida es válida y muestra
    un mensaje indicando si las coordenadas son correctas.
    Returns:
    True si la casilla es válida y False en caso contrario.
    """
    if es_casilla_valida(casilla):
        return True
    else :
        print("Casilla no válida")
        return False

def convertir_casilla(numero_origen: int, numero_destino: int, letra_origen: str, letra_destino: str) -> bool:
    """
    Comprueba si las coordenadas de las casillas de origen y destino
    corresponden a posiciones válidas del tablero.
    Lanza ValueError si alguna coordenada no es válida.
    """
    if numero_origen not in filas_dict or numero_destino not in filas_dict or letra_origen not in columnas_dict or letra_destino not in columnas_dict:
        raise ValueError("Alguna de las casillas no es correcta")

    return True


def pasar_fila_columna(casilla_origen : str, casilla_destino : str, numero_origen : int, num_destino : int, letra_origen : str, letra_destino :str , guardar : bool = True , mostrar : bool = True, tablero_auxiliar: Tablero | None = None) -> bool:

    """
    Comprueba y ejecuta un movimiento de ajedrez si cumple las reglas
    de movimiento y no deja al rey del jugador en jaque.

    Gestiona las capturas, la promoción de peones, la comprobación
    de jaque, jaque mate y ahogado. También permite actualizar el
    tablero y guardar el movimiento en el historial.

    Parámetros:
    guardar: Indica si el movimiento debe guardarse en el historial.
    mostrar: Indica si se debe actualizar la representación del tablero.
    Returns:
    True si el movimiento es válido y se ejecuta correctamente,
    False en caso contrario.
    """
    global estado
    movimiento_valido: bool = False

    if tablero_auxiliar is None:
        tablero_actual: Tablero = tablero
    else:
        tablero_actual = tablero_auxiliar

    try :
        # Se comprueba que las coordenadas de origen y destino sean válidas.
        if convertir_casilla(numero_origen, num_destino, letra_origen, letra_destino):
            fila : int = filas_dict[numero_origen]
            fila_destino : int = filas_dict[num_destino]
            columna : int = columnas_dict[letra_origen]
            columna_destino : int = columnas_dict[letra_destino]
            pieza_origen : Pieza | str = tablero_actual.tablero[fila][columna]
            pieza_destino : Pieza | str = tablero_actual.tablero[fila_destino][columna_destino]

            # Se comprueba que el jugador solo pueda mover las piezas de su propio color.
            if pieza_origen != "":
                if estado == "turno_blancas":
                    if pieza_origen.color == "blanca":
                        movimiento_valido = True
                    else:
                        if mostrar :
                            print("No puedes mover una pieza de negras")
                        movimiento_valido = False
                else:
                    if pieza_origen.color == "negras":
                        movimiento_valido = True
                    else:
                        if mostrar :
                            print("No puedes mover una pieza de blancas")
                        movimiento_valido = False
            else:
                movimiento_valido = False
                if mostrar :
                    print("La casilla de origen está vacía")

            if movimiento_valido:
                # Se impide capturar piezas del mismo color o al rey contrario.
                if pieza_destino != "":
                    if pieza_destino.nombre == "rey":
                        if mostrar :
                            print("No se puede capturar al rey")
                        destino_valido : bool = False
                    elif pieza_origen.color == pieza_destino.color:
                        if mostrar:
                            print("No se puede capturar")
                        destino_valido  = False
                    else:
                        destino_valido = True
                else:
                    destino_valido = True
            else:
                destino_valido = False

            movimiento_valido = movimiento_valido and destino_valido

            if movimiento_valido:
                # Se comprueba si el movimiento cumple las reglas de la pieza seleccionada.
                if pieza_origen.nombre == "torre":
                    movimiento_valido = pieza_origen.es_movimiento_valido(fila, fila_destino, columna, columna_destino, tablero_actual.tablero)

                elif pieza_origen.nombre == "alfil":
                    movimiento_valido = pieza_origen.es_movimiento_valido(fila, fila_destino, columna, columna_destino, tablero_actual.tablero)

                elif pieza_origen.nombre == "caballo":
                    movimiento_valido = pieza_origen.es_movimiento_valido(fila, fila_destino, columna, columna_destino, tablero_actual.tablero)

                elif pieza_origen.nombre == "peon":
                    movimiento_valido = pieza_origen.es_movimiento_valido(fila, fila_destino, columna, columna_destino, tablero_actual.tablero)

                elif pieza_origen.nombre == "rey":
                    movimiento_valido = pieza_origen.es_movimiento_valido(fila, fila_destino, columna, columna_destino, tablero_actual.tablero)

                elif pieza_origen.nombre == "dama":
                    movimiento_valido = pieza_origen.es_movimiento_valido(fila, fila_destino, columna, columna_destino, tablero_actual.tablero)

                if movimiento_valido:
                    # Se guarda la pieza de destino para poder restaurarla si el movimiento no es válido.
                    pieza_capturada : Pieza | str = tablero_actual.tablero[fila_destino][columna_destino]
                    tablero_actual.mover_pieza(fila, fila_destino, columna, columna_destino)

                    if tablero_actual.esta_en_jaque(pieza_origen.color):
                        # Se restaura el tablero a su estado anterior porque el movimiento deja al rey en jaque.
                        tablero_actual.mover_pieza(fila_destino, fila, columna_destino, columna)
                        tablero_actual.tablero[fila_destino][columna_destino] = pieza_capturada

                        movimiento_valido = False
                        if mostrar :
                            actualizar_tablero()
                            print("Movimiento inválido: tu rey quedaría/está en jaque")

                    else:
                        # Si el peón alcanza la última fila, se transforma en una dama.
                        if pieza_origen.nombre == "peon":
                            if (pieza_origen.color == "blanca" and fila_destino == 1) or (pieza_origen.color == "negras" and fila_destino == 8):
                                tablero_actual.tablero[fila_destino][columna_destino] = Dama(pieza_origen.color)

                        if mostrar and tablero_auxiliar is None :
                            actualizar_tablero()

                        if guardar :
                            historial.append(casilla_origen + " " + casilla_destino)
                            guardar_historial(historial, "partida.txt")

                        if pieza_origen.color == "blanca":
                            color_contrario : str = "negras"
                        else:
                            color_contrario = "blanca"

                        # Se comprueba si el rival puede realizar algún movimiento para determinar si hay jaque mate o ahogado.
                        if not tablero_actual.tiene_movimientos_validos(color_contrario):
                            # Se comprueba que el movimiento no deje al rey del jugador en jaque.
                            if tablero_actual.esta_en_jaque(color_contrario):
                                print("Jaque mate. Ganan las", pieza_origen.color)
                                if tablero_auxiliar is None:
                                    estado = "fin_partida"

                            else:
                                print("¡Ahogado! Empate")
                                if tablero_auxiliar is None:
                                    estado = "fin_partida"

                        elif tablero_actual.esta_en_jaque(color_contrario):
                            print("El rey", color_contrario, "está en jaque")


        if movimiento_valido == False:
            print("Movimiento no válido")

    except ValueError as error:
        print(error)
        movimiento_valido = False
    except OSError as error:
        print(error) 

    return movimiento_valido

def reproducir_historial(movimientos: list[str]) -> bool:
    """
    Reconstruye una partida guardada reproduciendo sus movimientos
    en el orden en que fueron realizados.

    Comprueba que cada movimiento tenga un formato válido y que
    pueda ejecutarse según las reglas del ajedrez. Alterna los turnos
    entre blancas y negras durante la reconstrucción.

    Parámetros:
        movimientos: Lista con los movimientos de la partida guardada.
    Returns:
        True si todos los movimientos se reproducen correctamente
        y False si se encuentra algún movimiento inválido.
    """
    global estado
    estado = "turno_blancas"

    for movimiento in movimientos:
        # Se separan las coordenadas introducidas para comprobar que el movimiento tenga el formato esperado.
        coordenadas : list[str] = movimiento.split()

        if len(coordenadas) != 2:
            return False

        origen : str = coordenadas[0]
        destino : str = coordenadas[1]

        if len(origen) != 2 or len(destino) != 2:
            return False

        if not origen[1].isdigit() or not destino[1].isdigit():
            return False

        letra_origen : str = origen[0] + " "
        numero_origen : int = int(origen[1])

        letra_destino : str = destino[0] + " "
        numero_destino : int = int(destino[1])

        movimiento_valido : bool = pasar_fila_columna(origen, destino, numero_origen, numero_destino, letra_origen, letra_destino, guardar =  False ,mostrar = False)

        if not movimiento_valido:
            return False

        if estado == "fin_partida":
            return True

        # Se alterna el turno después de reproducir correctamente cada movimiento.
        if estado == "turno_blancas":
            estado = cambio_turno_negras()
        else:
            estado = cambio_turno_blancas()

    return True


def evita_errores_entrada(mensaje: str) -> str:
    """Solicita una entrada y controla las interrupciones del usuario."""
    try:
        return input(mensaje)
    except KeyboardInterrupt:
        print("\nHasta pronto.")
        return "salir"
    except EOFError:
        print("\nHasta pronto.")
        return "salir"

# Si la partida guardada no puede reproducirse, se inicia una partida nueva.
inicializar_tablero()

# Se comprueba si existe una partida guardada para ofrecer la posibilidad de recuperarla.
if os.path.exists("partida.txt"):

    respuesta : str = evita_errores_entrada("¿Quieres continuar la partida anterior? (s/n): ").lower()

    if respuesta == "salir":
        estado = "fin_partida"

    elif respuesta.lower() == "s":

        try :
            historial: list[str] = cargar_historial("partida.txt")
            
        except FileNotFoundError:
            print("No se encontró el archivo de la partida anterior")
            inicializar_tablero()
            historial = []
            estado = "turno_blancas"
        else :
            # Se reconstruye el tablero aplicando los movimientos guardados en el archivo.
            if reproducir_historial(historial):
                print("Partida anterior recuperada correctamente")

            else:
                print("El archivo guardado no es válido")
                # Se descarta el historial inválido y se restablece una partida nueva.
                inicializar_tablero()
                historial = []
                estado = "turno_blancas"

    else:
        inicializar_tablero()
        historial = []
        estado = "turno_blancas"


if estado != "fin_partida":
    tablero.tablero_imprimir()

if estado != "fin_partida":
    # Se pregunta al usuario si desea visualizar gráficamente la partida
    respuesta_grafica: str = evita_errores_entrada("¿Quieres visualizar la partida gráficamente? (s/n): ").lower()
    # Se almacena la elección del usuario para activar o desactivar la visualización.
    ver_tablero_grafico: bool = respuesta_grafica == "s"
    # Se muestra el tablero gráficamente si el usuario ha elegido esta opción.
    if ver_tablero_grafico:
        mostrar_tablero_grafico(tablero)

# El bucle mantiene la partida activa hasta que se produce su finalización.

while estado != "fin_partida":

    if estado == "turno_blancas":
        print("Turno de blancas")
    elif estado == "turno_negras":
        print("Turno de negras")

    movimiento : str = evita_errores_entrada("Introduce origen y destino (o 'salir' para terminar):").lower()

    # Se permite finalizar la partida mediante una orden introducida por el usuario.   
    if movimiento == "salir":
        estado: str = "fin_partida"
        print("Fin de partida")
        break

    # La exportación no modifica el estado de la partida ni cambia el turno.
    if movimiento == "exportar" :
        try : 
            exportar_historial_csv(historial, "partida.csv")
        except OSError as error :
            print(error)
        else :
            print("Historial exportado correctamente")
        continue

    if movimiento == "estadisticas":
        recopilar_los_movimientos(historial)
        continue

    # Se separan las coordenadas introducidas para comprobar que el movimiento tenga el formato esperado.
    coordenadas : list[str] = movimiento.split()

    if len(coordenadas) != 2:
        print("Debes introducir dos casillas")
        continue

    origen : str = coordenadas[0]
    destino : str = coordenadas[1]

    if not es_casilla_valida(origen) or not es_casilla_valida(destino) :
        print("Alguna de las casillas no es correcta")
        continue        

    if not procesar_casilla(origen) or not procesar_casilla(destino):
        continue

    letra_origen : str = origen[0] + " "
    n : str = origen[1]
    numero_origen : int = int(n)

    letra_destino : str = destino[0] + " "
    n1 : str = destino[1]
    numero_destino : int = int(n1)

    movimiento_valido : bool = pasar_fila_columna(origen, destino ,numero_origen , numero_destino , letra_origen , letra_destino )

    if not movimiento_valido :
        continue

    if estado == "fin_partida":
        break
    # Se alternan los turnos únicamente cuando el movimiento se ha ejecutado correctamente.
    if estado == "turno_blancas":
        estado = cambio_turno_negras()
    else:
        estado = cambio_turno_blancas()
    # Se muestra el tablero gráficamente si el usuario ha activado esta opción.
    if ver_tablero_grafico:
        mostrar_tablero_grafico(tablero)