# Guía de Instalación y Uso de Logstash

> 📁 Ruta de datos: `/home/aibg/Documentos/dades.json`

---

## FASE 1 — Instalación de Java

```bash
apt update && apt install default-jre
```

```bash
java -version
```

✅ Resultado esperado: `openjdk version "11.0.x"`

---

## FASE 2 — Instalación de Logstash

```bash
apt install gnupg2
```

```bash
wget -qO - https://artifacts.elastic.co/GPG-KEY-elasticsearch | apt-key add -
```

```bash
apt-get install apt-transport-https
```

```bash
sh -c 'echo "deb https://artifacts.elastic.co/packages/7.x/apt stable main" > /etc/apt/sources.list.d/elastic-7.x.list'
```

```bash
apt-get update && apt-get install logstash
```

```bash
systemctl daemon-reload
systemctl enable logstash.service
systemctl start logstash.service
```

> ⚠️ Para las pruebas, detén el demonio antes de lanzar instancias manuales:

```bash
systemctl stop logstash.service
```

Ver logs si algo falla:

```bash
cat /var/log/logstash/logstash-plain.log
```

---

## FASE 3 — Primer pipeline (prueba básica)

```bash
cd /usr/share/logstash/
```

```bash
bin/logstash -e 'input { stdin {} } output { stdout {} }'
```

Si no coge la configuración:

```bash
bin/logstash -e 'input { stdin {} } output { stdout {} }' --path.settings /etc/logstash
```

> Espera a ver `Pipeline started`, escribe `hello world` y pulsa Enter.

---

## FASE 4 — Leer un fichero JSON

Crea el fichero de configuración:

```bash
nano /etc/logstash/conf.d/1er_logstash.conf
```

Contenido del fichero:

```ruby
input {
  file {
    path => "/home/aibg/Documentos/dades.json"
    start_position => "beginning"
    codec => "json"
  }
}
output {
  stdout { codec => rubydebug }
}
```

Lanza Logstash:

```bash
/usr/share/logstash/bin/logstash -f /etc/logstash/conf.d/1er_logstash.conf --path.settings /etc/logstash
```

En **otra terminal**, inserta un evento de prueba:

```bash
echo '{ "name":"Imma", "surname":" - Rius", "company":"ProveïdorA", "money":"300" }' >> "/home/aibg/Documentos/dades.json"
```

---

## FASE 5 — Filtro mutate (limpiar campos)

Edita el fichero de configuración:

```bash
nano /etc/logstash/conf.d/1er_logstash.conf
```

Contenido completo:

```ruby
input {
  file {
    path => "/home/aibg/Documentos/dades.json"
    start_position => "beginning"
    codec => "json"
  }
}

filter {
  mutate {
    remove_field => [ "@version" ]
    gsub => ["surname", " - ", ""]
  }
}

output {
  stdout { codec => rubydebug }
}
```

Lanza Logstash:

```bash
/usr/share/logstash/bin/logstash -f /etc/logstash/conf.d/1er_logstash.conf --path.settings /etc/logstash
```

Inserta un evento de prueba:

```bash
echo '{ "name":"Imma", "surname":" - Rius", "company":"ProveïdorA", "money":"300" }' >> "/home/aibg/Documentos/dades.json"
```

---

## FASE 6 — Sentencias de control (if/else)

Edita el fichero:

```bash
nano /etc/logstash/conf.d/1er_logstash.conf
```

Contenido completo:

```ruby
input {
  file {
    path => "/home/aibg/Documentos/dades.json"
    start_position => "beginning"
    codec => "json"
  }
}

filter {
  mutate {
    remove_field => [ "@version" ]
    gsub => ["surname", " - ", ""]
  }

  if [company] =~ /^Prov.*/ {
    mutate {
      add_field => { "type" => "Proveïdor" }
    }
  } else {
    mutate {
      add_field => { "type" => "Client" }
    }
  }
}

output {
  stdout { codec => rubydebug }
}
```

Lanza Logstash:

```bash
/usr/share/logstash/bin/logstash -f /etc/logstash/conf.d/1er_logstash.conf --path.settings /etc/logstash
```

Prueba con una empresa proveedora:

```bash
echo '{ "name":"Imma", "surname":" - Rius", "company":"ProveïdorA", "money":"300" }' >> "/home/aibg/Documentos/dades.json"
```

Prueba con una empresa cliente:

```bash
echo '{ "name":"Arnau", "surname":" - Foronda", "company":"Empresa1SA", "money":"100" }' >> "/home/aibg/Documentos/dades.json"
```

---

## FASE 7 — Filtro Grok

Edita el fichero:

```bash
nano /etc/logstash/conf.d/1er_logstash.conf
```

Contenido completo:

```ruby
input {
  file {
    path => "/home/aibg/Documentos/dades.json"
    start_position => "beginning"
    codec => "json"
  }
}

filter {
  grok {
    match => { "message" => [ "factura: %{WORD:name}-%{WORD:surname} \[%{WORD:company}\] %{NUMBER:money}" ] }
  }
}

output {
  stdout { codec => rubydebug }
}
```

> ⚠️ Los corchetes `[ ]` deben escaparse con `\[` y `\]` o dará error `_grokparsefailure`.

Lanza Logstash:

```bash
/usr/share/logstash/bin/logstash -f /etc/logstash/conf.d/1er_logstash.conf --path.settings /etc/logstash
```

Inserta un evento de prueba:

```bash
echo '{ "message":"factura: Nuria-Roca [Empresa2] 450" }' >> "/home/aibg/Documentos/dades.json"
```

---

## FASE 8 — Filtro GeoIP

Edita el fichero:

```bash
nano /etc/logstash/conf.d/1er_logstash.conf
```

Contenido completo:

```ruby
input {
  file {
    path => "/home/aibg/Documentos/dades.json"
    start_position => "beginning"
    codec => "json"
  }
}

filter {
  if [srcip] and [srcip] != "N/A" {
    cidr {
      add_tag => ["src_ip_priv"]
      address => ["%{srcip}"]
      network => ["172.16.0.0/12","10.0.0.0/8","192.168.0.0/16","169.254.0.0/16","0.0.0.0/32"]
    }
    if "src_ip_priv" not in [tags] {
      geoip {
        target => "src_geoip"
        source => "srcip"
        fields => ["city_name","continent_code","country_code2","country_name","latitude","longitude","location"]
      }
    }
  }
}

output {
  stdout { codec => rubydebug }
}
```

Lanza Logstash:

```bash
/usr/share/logstash/bin/logstash -f /etc/logstash/conf.d/1er_logstash.conf --path.settings /etc/logstash
```

Inserta una IP pública (tendrá geolocalización):

```bash
echo '{ "message":"factura: Pere-Lluch [Empresa3] 40", "srcip":"119.176.103.117" }' >> "/home/aibg/Documentos/dades.json"
```

Inserta una IP privada (solo etiqueta `src_ip_priv`, sin GeoIP):

```bash
echo '{ "message":"factura: Nuria-Roc [ProveïdorB] 10", "srcip":"192.168.1.10" }' >> "/home/aibg/Documentos/dades.json"
```

---

## Resumen de filtros

| Filtro | Para qué sirve |
|--------|----------------|
| `mutate` | Modificar, eliminar o añadir campos |
| `if/else` | Lógica condicional según valores |
| `grok` | Parsear texto libre con patrones |
| `geoip` | Geolocalizar IPs públicas |
| `cidr` | Detectar si una IP es de red privada |
