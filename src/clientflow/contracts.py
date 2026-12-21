"""Формирование договора по шаблону."""


def make_contract(deal, number):
    return {"number": number, "client": deal.client, "status": "draft"}
