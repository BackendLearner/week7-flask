
from sqlalchemy import select

from app.database import get_db_session
from app.models import Asset,Portfolio


class AssetRepository:

    def __init__(self):
        self.session = get_db_session()

    def get_all(self):
        stmt = select(Asset)
        return self.session.scalars(stmt).all()

    def get_by_id(self, asset_id):
        stmt = select(Asset).where(
            Asset.asset_id == asset_id
        )
        return self.session.scalar(stmt)

    def get_portfolio_by_id(self, portfolio_id):
        stmt = select(Portfolio).where(
              Portfolio.portfolio_id == portfolio_id
    )
        return self.session.scalar(stmt)


    def get_by_portfolio_and_name(self, portfolio_id, asset_name):
        stmt = select(Asset).where(
            Asset.portfolio_id == portfolio_id,
            Asset.asset_name == asset_name
        )
        return self.session.scalar(stmt)
    

    def create(self, asset_data):
        asset = Asset(**asset_data)
        self.session.add(asset)
        self.session.flush()
        return asset

    def update(self, asset, asset_data):
        for field, value in asset_data.items():
            setattr(asset, field, value)

        self.session.flush()
        return asset

    def delete(self, asset):
        self.session.delete(asset)
        self.session.flush()
