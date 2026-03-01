{{- define "demo.image" -}}
{{- $name := .Values.image.name | default "demo" }}
{{- $repo := .Values.image.repository | default "ghcr.io" }}
{{- $tag := .Values.image.tag | default .Chart.AppVersion }}
{{- printf "%s/%s:%s" $repo $name $tag }}
{{- end }}
