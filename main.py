from controlador.controller import controller
from vista.menu import menu_tk

if __name__ == "__main__":
    ctrl = controller()
    ui = menu_tk(ctrl)
    ui.loop()