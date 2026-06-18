def contar_fallos_por_ip(ruta_log:str) -> dict:
    failed_ips = {}
    with open(ruta_log, encoding="utf-8") as archivo:
        for linea in archivo:
            if "FAILED" in linea:
                ip_con_letras = linea.split()[3]
                ip_sin_letras = ip_con_letras.split("=")[1]
                if ip_sin_letras in failed_ips:
                    failed_ips[ip_sin_letras] = failed_ips[ip_sin_letras] + 1
                else:
                    failed_ips[ip_sin_letras] = 1
    return failed_ips        
            
datos_1 = contar_fallos_por_ip("auth.log")
print(datos_1)
