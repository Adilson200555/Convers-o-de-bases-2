def converter_tudo(valor, base):
    try:
        # Converter entrada para decimal
        if base == 'dec':
            decimal = int(valor)
        elif base == 'bin':
            decimal = int(valor, 2)
        elif base == 'hex':
            decimal = int(valor, 16)
        elif base == 'oct':
            decimal = int(valor, 8)
        else:
            return None

        return {
            "decimal": decimal,
            "binario": bin(decimal)[2:],
            "hexadecimal": hex(decimal)[2:].upper(),
            "octal": oct(decimal)[2:]
        }

    except:
        return None