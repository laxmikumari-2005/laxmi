/*Aggregate Function*/
--find the total no of orders
SELECT
COUNT(*) TotalOrders
FROM Sales.Orders

--find the total no.of orders additionally provide details such order ID , order date
SELECT
   OrderID,
   OrderDate,
   COUNT(*) OVER() TotalOrders
FROM Sales.Orders

--find the total no.of orders for each customers
SELECT
   OrderID,
   OrderDate,
   CustomerID,
   COUNT(*) OVER() TotalOrders,
   COUNT(*) OVER(PARTITION BY CustomerID) OrdersByCustomers
FROM Sales.Orders

--find the total no. of scores for the customers additionally provide all customers details
SELECT
*,
COUNT(*) OVER() TotalCustomersStar,
COUNT(1) OVER() TotalCustomersOne,
COUNT(Score) OVER() TotalScores,
COUNT(country) OVER() TotalCountries
FROM Sales.Customers

--check whether the tables 'orders' contains any duplicate rows
SELECT
*
FROM(
SELECT
  OrderID,
  COUNT(*) OVER(PARTITION BY OrderID) CheckPK
FROM Sales.OrdersArchive
)t WHERE CheckPK>1

/*SUM*/

/*find the total sales across all orders
and the total sales for each product
additionally provide details such order ID, order Date*/

SELECT
   OrderID,
   OrderDate,
   Sales,
   SUM(Sales) OVER () TotalSales,
   SUM(Sales) OVER(PARTITION BY ProductID) SalesByProducts
FROM Sales.Orders

--find the percentage contribution of each product`s sales to the total sales
SELECT
OrderID,
ProductID,
Sales,
SUM(Sales) OVER() TotalSales,
ROUND (CAST (Sales AS Float) / SUM(Sales) OVER() * 100,2) PercentageOfTotal
FROM Sales.Orders


/*AVERAGE*/
/*find the average sales across all orders
and find the average sales for each product
additionally provide  details such orderID,order date*/

SELECT
    OrderID,
    OrderDate,
    Sales,
    ProductID,
    AVG(Sales) OVER () AvgSales,
    AVG(Sales) OVER (PARTITION BY ProductID) AvgSalesByProducts
FROM Sales.Orders

--find the average scores of customers additionally provide details such customerID and Lastname
SELECT
  CustomerID,
  LastName,
  Score,
  COALESCE(Score,0) CustomerScore,
  AVG(Score) OVER () AvgScore,
  AVG(COALESCE(Score,0)) OVER() AvgScoreWithoutNull
FROM Sales.Customers

--find all orders where sales are higher than the average sales across all orders
SELECT
*
FROM(
  SELECT
    OrderID,
    ProductID,
    Sales,
    AVG(Sales) OVER() AvgSales
FROM Sales.Orders
)t WHERE Sales>AvgSales

/*find the highest and lowest sales of all orders
find the highest and lowest sales foreach product
additionally provide details such order ID , Order Date*/

SELECT
  OrderID,
  OrderDate,
  ProductID,
  Sales,
  MAX(Sales) OVER() HighestSales,
  MIN(Sales) OVER() LowestSales,
  MAX(Sales) OVER(PARTITION BY ProductID) HighestSalesByProduct,
  MIN(Sales) OVER(PARTITION BY ProductID) LowestSalesByProduct
FROM Sales.Orders

--show the employees who have the highest salaries
SELECT
*
FROM(
  SELECT
  *,
  MAX(Salary) OVER() HighestSalary
  FROM Sales.Employees
  )t WHERE Salary=HighestSalary

  --find the eviation of each sales from minimum and maximum sales amounts
  SELECT
     OrderID,
     OrderDate,
     ProductID,
     Sales,
     MAX(Sales) OVER() HighestSales,
     MIN(Sales) OVER() LowestSales,
     Sales-MIN(Sales) OVER() DeviationFromMin
 FROM Sales.Orders

 --calculate moving average of sales for each product over time
 SELECT
  OrderID,
  ProductID,
  OrderDate,
  Sales,
  AVG(Sales) OVER(PARTITION BY ProductID) AvgByProduct,
  AVG(Sales) OVER(PARTITION BY ProductID ORDER BY OrderDate) MovingAvg
FROM Sales.Orders

--calculate moving average of sales for each product over time, including only the next order
SELECT
  OrderID,
  ProductID,
  OrderDate,
  Sales,
  AVG(Sales) OVER(PARTITION BY ProductID) AvgByProduct,
  AVG(Sales) OVER(PARTITION BY ProductID ORDER BY OrderDate) MovingAvg,
  AVG(Sales) OVER(PARTITION BY ProductID ORDER BY OrderDate ROWS BETWEEN CURRENT ROW AND 1 FOLLOWING) RollingAvg
FROM Sales.Orders