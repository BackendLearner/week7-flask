
from flask import jsonify, request

from app.assets import asset_bp
from app.assets.service import AssetService
from app.assets.schemas import AssetCreateSchema, AssetUpdateSchema


@asset_bp.get("/", strict_slashes=False)
def get_assets():
    service = AssetService()
    assets = service.get_all_assets()

    return jsonify([
        {
            "asset_id": asset.asset_id,
            "portfolio_id": asset.portfolio_id,
            "asset_name": asset.asset_name,
            "asset_type": asset.asset_type,
            "city": asset.city,
            "asset_value": str(asset.asset_value),
        }
        for asset in assets
    ]), 200


@asset_bp.get("/<int:asset_id>")
def get_asset(asset_id):
    service = AssetService()
    asset = service.get_asset_by_id(asset_id)

    return jsonify({
        "asset_id": asset.asset_id,
        "portfolio_id": asset.portfolio_id,
        "asset_name": asset.asset_name,
        "asset_type": asset.asset_type,
        "city": asset.city,
        "asset_value": str(asset.asset_value),
    }), 200



@asset_bp.post("/")
def create_asset():
    data = AssetCreateSchema.model_validate(
        request.get_json()
    )

    service = AssetService()
    asset = service.create_asset(data.model_dump())

    return jsonify({
        "message": "Asset created successfully",
        "asset_id": asset.asset_id,
        "portfolio_id": asset.portfolio_id,
        "asset_name": asset.asset_name,
        "asset_type": asset.asset_type,
        "city": asset.city,
        "asset_value": str(asset.asset_value),
    }), 201


@asset_bp.put("/<int:asset_id>")
def update_asset(asset_id):
    data = AssetUpdateSchema.model_validate(
        request.get_json()
    )

    service = AssetService()
    asset = service.update_asset(
        asset_id,
        data.model_dump(),
    )

    return jsonify({
        "message": "Asset updated successfully",
        "asset_id": asset.asset_id,
        "asset_name": asset.asset_name,
    }), 200


@asset_bp.delete("/<int:asset_id>")
def delete_asset(asset_id):
    service = AssetService()
    service.delete_asset(asset_id)

    return "", 204


# @asset_bp.get("/test-error")
# def test_error():
#     raise RuntimeError("This is a test error")