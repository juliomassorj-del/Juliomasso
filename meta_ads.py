import os
from dotenv import load_dotenv
from facebook_business.api import FacebookAdsApi
from facebook_business.adobjects.adaccount import AdAccount
from facebook_business.adobjects.user import User

load_dotenv()


def connect():
    access_token = os.getenv("META_ACCESS_TOKEN")
    if not access_token:
        raise ValueError("META_ACCESS_TOKEN not set in .env")

    FacebookAdsApi.init(access_token=access_token)
    return FacebookAdsApi.get_default_api()


def get_ad_accounts():
    connect()
    me = User(fbid="me")
    accounts = me.get_ad_accounts(fields=[
        AdAccount.Field.id,
        AdAccount.Field.name,
        AdAccount.Field.account_status,
        AdAccount.Field.currency,
    ])
    return list(accounts)


def get_campaigns(ad_account_id: str):
    from facebook_business.adobjects.campaign import Campaign

    connect()
    account = AdAccount(ad_account_id)
    campaigns = account.get_campaigns(fields=[
        Campaign.Field.id,
        Campaign.Field.name,
        Campaign.Field.status,
        Campaign.Field.objective,
        Campaign.Field.daily_budget,
        Campaign.Field.lifetime_budget,
    ])
    return list(campaigns)


if __name__ == "__main__":
    print("Connecting to Meta Ads API...")
    connect()
    print("Connected successfully.\n")

    print("Fetching ad accounts...")
    accounts = get_ad_accounts()
    if not accounts:
        print("No ad accounts found.")
    else:
        for acc in accounts:
            print(f"  - {acc[AdAccount.Field.name]} (ID: {acc[AdAccount.Field.id]}, Status: {acc[AdAccount.Field.account_status]})")
            print(f"\nFetching campaigns for account {acc[AdAccount.Field.id]}...")
            try:
                campaigns = get_campaigns(acc[AdAccount.Field.id])
                if not campaigns:
                    print("  No campaigns found.")
                else:
                    from facebook_business.adobjects.campaign import Campaign
                    for c in campaigns:
                        print(f"  - [{c[Campaign.Field.status]}] {c[Campaign.Field.name]} (ID: {c[Campaign.Field.id]})")
            except Exception as e:
                print(f"  Error fetching campaigns: {e}")
