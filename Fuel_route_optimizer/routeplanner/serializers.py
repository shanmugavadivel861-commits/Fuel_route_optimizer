from rest_framework import serializers


class RouteRequestSerializer(serializers.Serializer):
    start = serializers.ListField(
        child=serializers.FloatField(),
        min_length=2,
        max_length=2
    )

    end = serializers.ListField(
        child=serializers.FloatField(),
        min_length=2,
        max_length=2
    )


class RouteOptimizationSerializer(serializers.Serializer):
    start = serializers.ListField(
        child=serializers.FloatField(),
        min_length=2,
        max_length=2
    )

    end = serializers.ListField(
        child=serializers.FloatField(),
        min_length=2,
        max_length=2
    )