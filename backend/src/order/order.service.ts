/* eslint-disable @typescript-eslint/no-unsafe-return */
import Redis from 'ioredis';
import { Injectable } from '@nestjs/common';

const redis = new Redis({
  host: process.env.REDIS_HOST || '127.0.0.1',
  port: Number(process.env.REDIS_PORT) || 6379,
});

@Injectable()
export class OrderService {
  async findOrder(id: string) {
    const cache = await redis.get(id);

    if (cache) {
      console.log('buscando do cache');
      return JSON.parse(cache);
    }

    console.log('buscando do banco');

    const fakeDb = {
      id,
      status: 'PAGO',
      total: 150,
    };

    await redis.set(id, JSON.stringify(fakeDb), 'EX', 60);

    return fakeDb;
  }
}
