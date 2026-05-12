# ============================================================
# DICCIONARIO DE DELITOS INFORMÁTICOS
# ============================================================

delitos_informaticos = {
    "acceso_no_autorizado": {
        "descripcion": "Entrar a un sistema o cuenta sin permiso.",
        "ejemplo": "Hackear el correo de otra persona.",
        "consecuencia": "Hasta 2 años de prisión."
    },
    
    "phishing": {
        "descripcion": "Engañar para robar datos personales.",
        "ejemplo": "Correo falso del banco.",
        "consecuencia": "Hasta 9 años de prisión."
    },

    "fraude_electronico": {
        "descripcion": "Robar dinero usando internet.",
        "ejemplo": "Tienda falsa en línea.",
        "consecuencia": "Hasta 12 años de prisión."
    },

    "malware": {
        "descripcion": "Programa malicioso que daña equipos.",
        "ejemplo": "Virus ransomware.",
        "consecuencia": "Hasta 8 años de prisión."
    },

    "robo_de_identidad": {
        "descripcion": "Usar datos personales de otra persona.",
        "ejemplo": "Sacar un crédito con datos ajenos.",
        "consecuencia": "Hasta 5 años de prisión."
    },

    "ciberacoso": {
        "descripcion": "Acosar o intimidar por internet.",
        "ejemplo": "Amenazas en redes sociales.",
        "consecuencia": "Multas y prisión."
    },

    "suplantacion_de_identidad": {
        "descripcion": "Hacerse pasar por otra persona.",
        "ejemplo": "Crear un perfil falso.",
        "consecuencia": "Sanciones legales."
    },

    "pirateria_software": {
        "descripcion": "Copiar o distribuir programas ilegales.",
        "ejemplo": "Descargar software crackeado.",
        "consecuencia": "Multas y prisión."
    },

    "espionaje_informatico": {
        "descripcion": "Robar información confidencial.",
        "ejemplo": "Instalar spyware.",
        "consecuencia": "Prisión y multas."
    },

    "sabotaje_informatico": {
        "descripcion": "Dañar sistemas o redes.",
        "ejemplo": "Borrar bases de datos.",
        "consecuencia": "Hasta 10 años de prisión."
    }
}

# ============================================================
# MOSTRAR LOS 10 DELITOS
# ============================================================


print("=" * 60)
print("      CATÁLOGO DE DELITOS INFORMÁTICOS")
print("=" * 60)

for i, (clave, info) in enumerate(delitos_informaticos.items(), start=1):

    nombre = clave.replace("_", " ").upper()

    print(f"\n{i}. {nombre}")
    print(f"   📌 Descripción : {info['descripcion']}")
    print(f"   🔍 Ejemplo     : {info['ejemplo']}")
    print(f"   ⚖️ Consecuencia: {info['consecuencia']}")

print("\n" + "=" * 60)
print("        FIN DEL CATÁLOGO")
print("=" * 60)