from flask import Flask, request
app=Flask(__name__)
@app.route('/')
def home ():
     return"ESCOLAR BOX"

@app.route ('/about')
def about ():
     return """
     <htm1>
          <head>
               <title> Acerca de </title>
          </head>
          <body>
               <h2> sobre nosotros </h2>
               <p> este es un ejemplo generico  de  un negocio de venta de un producto artenales.</p>
          </body>
     </htm1>
     """

@app.route('sumar/', methods = ['GET'])
def sumar():
     num1 = request.args.get('num1', type = float)
     num2 = request.args.get('num2', type = float)
     if num1 is None or num2 is None:
          return "Error: Faltan parametros(num1 o num2)", 400
     
     resultado = num1+num2
     return f"Resultado: {resultado}"

if __name__ == '__main__':
     app.run(debug=True)