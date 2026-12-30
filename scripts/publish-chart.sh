#!/bin/sh
set -eu

chart_dir=$1
package_dir=$2
registry=$3
name=$(yq e -e '.name' "$chart_dir/Chart.yaml")
version=$(yq e -e '.version' "$chart_dir/Chart.yaml")
archive="$package_dir/$name-$version.tgz"

helm push "$archive" "oci://$registry"
case "$name" in
    cardinal-gateway|lakerunner|maestro)
        helm push "$archive" "oci://ghcr.io/cardinalhq/charts"
        ;;
esac
