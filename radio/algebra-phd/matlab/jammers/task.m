% количество приёмников
receivers.count = 10;
% шаг между приёмниками (в длинах волн)
receivers.step = 0.3;
% мощность шумов
receivers.noise = 2;
% объём выборки
volume = 100;

% источники излучения
jammers = [40, 5; -20, 3];

% полезный сигнал
echo = 5;

% выборка огибающих
sample = signals(receivers, jammers, volume);
% оценка ковариационной матрицы
covariance = sample*sample'/receivers.count;

% пеленгационный рельеф
angles = -90:1:90;
quadric = zeros(1, size(angles, 2));
for number = 1:size(angles, 2)
    % вектор направления
    vector = direction(receivers, angles(number));
    % рельеф
    quadric(number) = abs(vector' * covariance * vector);
end
semilogy(angles, quadric)
grid on

% весовой вектор
weights = covariance \ direction(receivers, echo);
weights = weights / norm(weights);
% мощности
output = zeros(1, size(angles, 2));
for number = 1:size(angles, 2)
    vector = direction(receivers, angles(number));
    output(number) = weights' * vector;
end
semilogy(angles, abs(output).^2)
grid on

% вектор направления
function vector = direction(receivers, angle)
    phase_step = 2 * pi * receivers.step * sin(deg2rad(angle));
    vector = exp(1i*(0:1:(receivers.count-1))'*phase_step);
end

% реализация огибающих
function sample = signals(receivers, jammers, volume)
    % шумы
    sample = randn(receivers.count, volume) + 1i * randn(receivers.count, volume);

    for number = 1 : size(jammers,1)
        % сигналы
        signal = jammers(number, 2) * (randn(1, volume) + 1i * randn(1, volume));
        % добавление
        sample = sample + direction(receivers, jammers(number,1)) * signal;
    end
end
