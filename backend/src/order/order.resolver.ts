import { Resolver, Query, Args } from '@nestjs/graphql';
import { OrderService } from './order.service';
import { ObjectType, Field } from '@nestjs/graphql';

@ObjectType()
class Order {
  @Field()
  id: string;

  @Field()
  status: string;

  @Field()
  total: number;
}

@Resolver()
export class OrderResolver {
  constructor(private service: OrderService) {}

  @Query(() => Order)
  order(@Args('id') id: string) {
    return this.service.findOrder(id);
  }
}
