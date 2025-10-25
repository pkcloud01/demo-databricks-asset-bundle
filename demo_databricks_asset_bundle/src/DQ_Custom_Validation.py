# Databricks notebook source
# MAGIC %sql
# MAGIC SELECT * FROM retail.coffee_demo.ai_coeff_eod group by 1 having count(*)>1