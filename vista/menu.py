import tkinter as tk
from tkinter import ttk, messagebox


class menu_tk:
    def __init__(self, ctrl):
        self.ctrl = ctrl


        # ventana principal
        self.root = tk.Tk()
        self.root.title("Sistema de turnos Medicos - Cola FIFO (Tkinter)")
        self.root.geometry("760x540")
        self.root.minsize(680, 480)

        # formulario Nuevo turno----------------
        frm = ttk.LabelFrame(self.root, text="Nuevo Turno")
        frm.pack(fill="x", padx=12, pady=8)
        frm.columnconfigure(1, weight=1)

        ttk.Label(frm, text="Nombre:").grid(row=0, column=0, padx= 6, pady=6, sticky="e")
        self.ent_nombre = ttk.Entry(frm)
        self.ent_nombre.grid(row=0, column=1, padx=6, pady=6, sticky="we")

        ttk.Label(frm,text="Edad:").grid(row=1, column=0, padx=6, pady=6, sticky="e")
        self.ent_edad = ttk.Entry(frm)
        self.ent_edad.grid(row=1, column=1, padx=6, pady=6, sticky="we")

        ttk.Label(frm, text="Especialidad:").grid(row=2, column=0, padx=6, pady=6, sticky="ne")
        self.var_esp = tk.StringVar(value="Medicina General")
        esp_frame = ttk.Frame(frm)
        esp_frame.grid(row=2, column=1, padx=6, pady=6, sticky="w")
        #radiobuttons individuales
        ttk.Radiobutton(esp_frame, text="Medicina General", value="Medicina General", variable=self.var_esp).pack(anchor="w")
        ttk.Radiobutton(esp_frame, text="Pediatria", value="Pediatria", variable=self.var_esp).pack(anchor="w")
        ttk.Radiobutton(esp_frame, text="Ginecologia", value="Ginecologia", variable=self.var_esp).pack(anchor="w")
        ttk.Radiobutton(esp_frame, text="Dermatologia", value="Dermatologia", variable=self.var_esp).pack(anchor="w")

        # botones de accion
        btns = ttk.Frame(frm)
        btns.grid(row=0, column=2, rowspan=3, padx=8, pady=6, sticky="ns")
        ttk.Button(btns, text="Nuevo Turno", command=self._ruta_nuevo_turno).pack(fill="x", pady=4)
        ttk.Button(btns, text="Atender Paciente", command=self._ruta_atender).pack(fill="x", pady=4)
        ttk.Button(btns, text="Refrescar Cola", command=self._ruta_refrescar).pack(fill="x", pady=4)
        ttk.Button(btns, text="Exportar Graphviz", command=self._ruta_exportar_graphviz).pack(fill="x", pady=4)
        ttk.Button(btns, text="Salir", command=self.root.destroy).pack(fill="x", pady=4)

        #-------- tabla de la cola --------------------------------------
        tabla_frame = ttk.LabelFrame(self.root, text="Cola de Turnos (FIFO)")
        tabla_frame.pack(fill="both", expand=True, padx=12, pady=8)

        cols = ("nombre", "edad", "especialidad", "t_at", "t_esp", "t_tot")
        self.tv = ttk.Treeview(tabla_frame, columns=cols, show="headings", height=12)
        self.tv.heading("nombre", text="Nombre")
        self.tv.heading("edad", text="Edad")
        self.tv.heading("especialidad", text="Especialidad")
        self.tv.heading("t_at", text="Atención (min)")
        self.tv.heading("t_esp", text="Espera (min)")
        self.tv.heading("t_tot", text="Total (min)")
        self.tv.pack(fill="both", expand=True)

        self.lbl_estado = ttk.Label(self.root, text="Listo", anchor="w")
        self.lbl_estado.pack(fill="x", padx=12, pady=4)

        self._refrescar_tabla()

    #------------ Rutas ------------------------------
    def _ruta_nuevo_turno(self):
        nombre = self.ent_nombre.get()
        edad = self.ent_edad.get()
        esp = self.var_esp.get()
        ok, msg = self.ctrl.nuevo_turno(nombre, edad, esp)
        if ok:
            self._limpiar_form()
            self._refrescar_tabla()
            self._set_estado(msg)
        else:
            messagebox.showerror("Entrada invalida", msg)
            self._set_estado(msg)

    def _ruta_atender(self):
        ok, p, msg = self.ctrl.atender_paciente()
        if ok:
            self._refrescar_tabla()
            messagebox.showinfo(
                "Paciente atendido",
                f"Nombre: {p.nombre}\nEdad: {p.edad}\nEsp.: {p.especialidad}\nAtención: {p.tiempo_atencion} min"
            )

            self._set_estado("Paciente atendido")
        else:
            messagebox.showwarning("Cola", msg)
            self._set_estado(msg)

    def _ruta_refrescar(self):
        self._refrescar_tabla()
        self._set_estado("Cola actualizada")

    def _ruta_exportar_graphviz(self):
        try:
            dot = self._generar_dot()
            with open("cola_turnos.dot", "w", encoding="utf-8") as f:
                f.write(dot)
            try:
                from graphviz import Source
                src = Source(dot)
                src.render("cola_turnos", format="png", cleanup = True)
                messagebox.showinfo("Graphviz", "Generados: cola_turnos.dot y cola_turnos.png")
            except Exception:
                messagebox.showinfo("Graphviz", "Generado: cola-turnos.dot (instala Graphviz para exportar PNG)")
            self._set_estado("Graphviz exportado")
        except Exception as e:
            messagebox.showerror("Graphviz", f"Error: {e}")
            self._set_estado("Error al exportar Graphviz")

#------------ Utilidades para la GUI ------------------------
    def _generar_dot(self):
        encabezado = (
            "digraph cola {\n"
            "  rankdir=LR;\n"
            "  node [shape=record, style=filled, fillcolor=lightyellow];\n"
        )
        # front con salto de línea
        cuerpo = '  front [shape=oval, fillcolor=lightblue, label="front"];\n'
        anterior_id = "front"
        idx = 0

        for p in self.ctrl.ver_cola():
            nodo_id = f"n{idx}"
            etiqueta = (
                f"{p.nombre} | Edad: {p.edad} | {p.especialidad} | "
                f"Tiempo de Atención: {p.tiempo_atencion} | "
                f"Tiempo de espera: {p.tiempo_espera} | "
                f"Tiempo total: {p.tiempo_total}"
            )
            # cada línea que agregas termina con \n
            cuerpo += f'  {nodo_id} [label="{etiqueta}"];\n'
            cuerpo += f"  {anterior_id} -> {nodo_id};\n"
            anterior_id = nodo_id
            idx += 1

        # cierra con back siempre (sirve también cuando la cola está vacía)
        cuerpo += (
            f"  {anterior_id} -> back [style=dashed];\n"
            '  back [shape=oval, fillcolor=lightblue, label="back"];\n'
        )

        return encabezado + cuerpo + "}\n"
        

    def _refrescar_tabla(self):
        #limpiar tabla
        for iid in self.tv.get_children():
            self.tv.delete(iid)
        #insertar fila por fila
        for p in self.ctrl.ver_cola():
            self.tv.insert("", "end", values=(
                p.nombre, p.edad, p.especialidad,
                p.tiempo_atencion, p.tiempo_espera, p.tiempo_total
            ))
        self._set_estado(f"En cola: {self.ctrl.tamanio_cola()} paciente(s)")

    def _limpiar_form(self):
        self.ent_nombre.delete(0, tk.END)
        self.ent_edad.delete(0, tk.END)
        self.var_esp.set("Medicina General")

    def _set_estado(self, txt):
        if not hasattr(self, "lbl_estado"):
            self.lbl_estado = ttk.Label(self.root, anchor="w")
            self.lbl_estado.pack(fill="x", padx=12, pady=4)
        self.lbl_estado.config(text=txt)

    def loop(self):
        self.root.mainloop()




                    
