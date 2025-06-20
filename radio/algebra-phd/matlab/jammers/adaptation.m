function  adaptation( receivers, jammers, volume, echo )
%ADAPTATION адаптация
%   receivers - набор приёмников
%   jammers - источники излучения (матрица)
%       [ угол направления источника 1 в градусах, мощность источника 1 ]
%       ...
%       [ угол направления источника M в градусах, мощность источника M ]
%   volume - объём выборки при оценке ковариационной матрицы
%       если volume = 0, то используется точная ковариационная матрица
%   echo - угол эхо-сигнала в градусах

    if volume == 0
        covariance = receivers . covariance ( jammers );
    else
        sample = receivers . sampling ( jammers, volume );
        covariance = sample * sample' / volume;
    end
    % оптимальный весовой вектор
    weights = covariance \ receivers . directions ( echo );
    weights = weights / norm(weights);

    power = @(angles) abs ( weights' * receivers . directions ( angles ) ).^2;

    angles = -90 : 0.01 : 90;
    % мощности с разных направлений
    powers = power(angles);

    figure
    % проекции в направлениях
    semilogy ( angles, powers, 'b' );
    hold on
    % проекции в направлении источников излучения
    for number = 1 : size ( jammers, 1 )
        semilogy ( jammers( number, 1 ), power ( jammers( number, 1 ) ), '*r' );
    end
    % проекция в направлении полезного сигнала
    semilogy ( echo, power(echo), 'd' )
    hold off
    grid on
    xticks(-90:10:90)
end