import flet as ft

def main(page:ft.Page):
    page.title="Productos"
    page.window.min_width=600
    page.window.min_height=400

    producto = ft.TextField(label="Nombre del producto")
    precio = ft.TextField(label="Precio", keyboard_type=ft.KeyboardType.NUMBER)
    cantidad = ft.TextField(label="cantidad", keyboard_type=ft.KeyboardType.NUMBER)
    resultado = ft.Text()

    def calcular(e):
        try:
            nombre = producto.value
            p = float(precio.value)
            c = int(cantidad.value)

            if nombre == "":
                resultado.value = "Datos invalido"
            else:
                total = p*c
                resultado.value=(f"Producto: {nombre}\n Precio ${p}\n Cantidad: {c}\n total: ${total}")
        except:
            resultado.value = "Datos invalidos"

        page.update

    boton = ft.ElevatedButton("Calcular Total", on_click=calcular)

    page.add(ft.Column([producto,precio,cantidad,boton,resultado]))

if __name__=="__main__":
    ft.run(main)