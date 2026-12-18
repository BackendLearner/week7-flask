
from sqlalchemy.exc import IntegrityError

from app.assets.repository import AssetRepository
from app.errors import NotFoundError, ConflictError


class AssetService:

    def __init__(self):
        self.repository = AssetRepository()
        self.session = self.repository.session

    def get_all_assets(self):
        return self.repository.get_all()

    def get_asset_by_id(self, asset_id):
        asset = self.repository.get_by_id(asset_id)

        if asset is None:
            raise NotFoundError()

        return asset

    def validate_asset_data(self, asset_data, current_asset_id=None):
        # Check whether the portfolio exists
        portfolio = self.repository.get_portfolio_by_id(
            asset_data["portfolio_id"]
        )

        if portfolio is None:
            raise NotFoundError("Portfolio not found")

        # Check whether the asset name already exists in this portfolio
        existing_asset = self.repository.get_by_portfolio_and_name(
            asset_data["portfolio_id"],
            asset_data["asset_name"]
        )

        if (
            existing_asset is not None
            and existing_asset.asset_id != current_asset_id
        ):
            raise ConflictError(
                "An asset with this name already exists in this portfolio"
            )

    def create_asset(self, asset_data):
        try:
            self.validate_asset_data(asset_data)
            asset = self.repository.create(asset_data)
            self.session.commit()
            return asset

        except IntegrityError:
            self.session.rollback()
            raise ConflictError(
                "Duplicate asset name or invalid portfolio reference"
            )

        except Exception:
            self.session.rollback()
            raise

    def update_asset(self, asset_id, asset_data):
        try:
            asset = self.get_asset_by_id(asset_id)
            self.validate_asset_data(asset_data, asset.asset_id)
            self.repository.update(asset, asset_data)
            self.session.commit()
            return asset

        except IntegrityError:
            self.session.rollback()
            raise ConflictError(
                "Duplicate asset name or invalid portfolio reference"
            )

        except Exception:
            self.session.rollback()
            raise

    def delete_asset(self, asset_id):
        try:
            asset = self.get_asset_by_id(asset_id)
            self.repository.delete(asset)
            self.session.commit()

        except IntegrityError:
            self.session.rollback()
            raise ConflictError(
                "Cannot delete this asset because related records exist"
            )

        except Exception:
            self.session.rollback()
            raise
