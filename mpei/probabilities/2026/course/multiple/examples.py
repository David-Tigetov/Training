import scipy.stats as stats
import numpy

# пример с тремя монетками
# вероятности выпадения гербов
p = numpy.array([0.3, 0.4, 0.8])
# количество бросков
n = numpy.array([2, 3, 3])
# вероятности выбора монеток (безусловные)
coin_mar = numpy.array([0.5, 0.2, 0.3])

# значения количества гербов
mark_val = numpy.array(list(range(numpy.max(n)+1)))
print('Mark values')
print(mark_val)

# номера монет
coin_val = numpy.array((1, 2, 3))
print('Coin values')
print(coin_val)

# условные распределения количеств гербов
mark_con_prob = numpy.zeros((len(coin_mar), numpy.max(n)+1))
# биномиальные вероятности
for coin in range(len(coin_mar)):
    columns = list(range(n[coin]+1))
    mark_con_prob[coin, columns] = stats.binom.pmf(columns, n[coin], p[coin])
print('Mark conditionals')
print(mark_con_prob)

# совместное распределение
joint = numpy.zeros((len(coin_mar), numpy.max(n)+1))
# умножаем на вероятности выбора монет
for coin in range(len(coin_mar)):
    joint[coin, :] = coin_mar[coin] * mark_con_prob[coin,:]
print('Joint')
print(joint)

# маргинальное распределение количества гербов
mark_mar = numpy.sum(joint, axis=0)
print('Mark marginal')
print(mark_mar)

# условные распределения монет
coin_con_prob = numpy.zeros_like(joint)
for number in range(joint.shape[1]):
    coin_con_prob[:, number] = joint[:, number] / mark_mar[number]
print('Coin conditional probabilities')
print(coin_con_prob)

def first(values, probabilities):
    return numpy.sum(values @ probabilities)

def second(values, probabilities):
    return numpy.sum(numpy.pow(values, 2) @ probabilities)

# математическое ожидание количества гербов
mark_mar_exp = first(mark_val, mark_mar)
print('Mark expectation')
print(mark_mar_exp)

# дисперсия количества гербов
mark_mar_sec = second(mark_val, mark_mar)
mark_mar_var = mark_mar_sec - mark_mar_exp**2
print('Mark second')
print(mark_mar_sec)
print('Mark variance')
print(mark_mar_var)

# математическое ожидание номера монеты
coin_mar_exp = first(coin_val, coin_mar)
print('Coin expectation')
print(coin_mar_exp)

# дисперсия номера монеты
coin_mar_sec = second(coin_val, coin_mar)
coin_mar_var = coin_mar_sec - coin_mar_exp**2
print('Coin second')
print(coin_mar_sec)
print('Coin variance')
print(coin_mar_var)

cm_exp = 0.0
for row in range(joint.shape[0]):
    for column in range(joint.shape[1]):
        cm_exp += (row+1) * column * joint[row, column]
covariance = cm_exp - coin_mar_exp * mark_mar_exp
print('Multiplication')
print(cm_exp)
print('Covariance')
print(covariance)

# оптимальная линейная оценка
mark_lin_est = mark_mar_exp + covariance / coin_mar_var * (coin_val - coin_mar_exp)
print('Mark linear estimates')
print(mark_lin_est)

# условные математические ожидания количества гербов
mark_con_exps = numpy.zeros(mark_con_prob.shape[0])
for column in range(mark_con_prob.shape[1]):
    mark_con_exps += mark_con_prob[:, column] * column
print('Mark conditional expectations')
print(mark_con_exps)

# оптимальная линейная оценка
coin_lin_est = coin_mar_exp + covariance / mark_mar_var * (mark_val - mark_mar_exp)
print('Coin linear estimates')
print(coin_lin_est)

# условные математические ожидания номера монеты
coin_con_exps = numpy.zeros(coin_con_prob.shape[1])
for row in range(coin_con_prob.shape[0]):
    coin_con_exps += (row+1) * coin_con_prob[row, :]
print('Coin conditional expectations')
print(coin_con_exps)
